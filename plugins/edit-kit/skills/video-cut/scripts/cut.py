#!/usr/bin/env python3
"""Plan and render a talking-head cut. Never touches the source files.

1) plan: words.json -> keep.json (drops pauses longer than --max-pause and any ranges you list)
   python3 cut.py plan words.json -o keep.json [--max-pause 0.5] [--pad 0.08] [--drop drops.txt]
       drops.txt: one range per line, "12.30-15.80  # first take of the intro" (seconds or mm:ss.xx)

2) render: keep.json -> new video
   python3 cut.py render keep.json -o cut.mp4 [--av-offset 0.04] [--preview]
       --av-offset S : picture lags the sound by S seconds (lips late) -> picture is moved earlier.
                       Negative if the picture is early.
       --preview     : fast low-quality render for checking.

keep.json format (you may edit it by hand or have Claude write it):
{
  "sources": ["/abs/raw.mov", "/abs/pickup_line12.mov"],
  "segments": [ {"src": 0, "start": 3.12, "end": 9.80, "note": "L2"},
                {"src": 1, "start": 0.40, "end": 3.10, "note": "new take of L12"} ]
}
"""
import argparse
import json
import os
import subprocess
import sys


def parse_t(s):
    s = s.strip()
    if ":" in s:
        m, sec = s.split(":", 1)
        return int(m) * 60 + float(sec)
    return float(s)


def plan(a):
    words = json.load(open(a.words))
    drops = []
    if a.drop:
        for line in open(a.drop):
            line = line.split("#", 1)[0].strip()
            if not line:
                continue
            x, y = line.split("-", 1)
            drops.append((parse_t(x), parse_t(y)))

    def dropped(w):
        mid = (w["start"] + w["end"]) / 2
        return any(x <= mid <= y for x, y in drops)

    kept = [w for w in words if not dropped(w)]
    segs = []
    for w in kept:
        s, e = max(0.0, w["start"] - a.pad), w["end"] + a.pad
        if segs and s - segs[-1][1] <= a.max_pause:
            segs[-1][1] = max(segs[-1][1], e)
        else:
            segs.append([s, e])
    # cap any remaining silence inside a segment is not needed: gaps > max_pause already split
    src = os.path.abspath(a.source) if a.source else None
    out = {"sources": [src] if src else ["<set the raw video path here>"],
           "segments": [{"src": 0, "start": round(s, 3), "end": round(e, 3)} for s, e in segs]}
    json.dump(out, open(a.o, "w"), indent=1)
    total = words[-1]["end"] if words else 0
    kept_t = sum(e - s for s, e in segs)
    print(f"{len(segs)} segments, keeps {kept_t:.1f}s of {total:.1f}s ({100*kept_t/max(total,1e-9):.0f}%), "
          f"{len(words)-len(kept)} words dropped by ranges -> {a.o}")


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate", "-of", "json", path],
                       capture_output=True, text=True, check=True)
    st = json.loads(r.stdout)["streams"][0]
    n, d = st["r_frame_rate"].split("/")
    return st["width"], st["height"], float(n) / float(d)


def render(a):
    k = json.load(open(a.keep))
    srcs, segs = k["sources"], k["segments"]
    for p in srcs:
        if not os.path.exists(p):
            sys.exit(f"source not found: {p}")
    if os.path.abspath(a.o) in [os.path.abspath(p) for p in srcs]:
        sys.exit("refusing to overwrite a source file")
    W, H, FPS = probe(srcs[0])
    used = sorted({s["src"] for s in segs})
    inputs, fc = [], []
    for i in used:
        inputs += ["-i", srcs[i]]
    idx = {src: n for n, src in enumerate(used)}
    count = {src: sum(1 for s in segs if s["src"] == src) for src in used}
    for src in used:
        n, c = idx[src], count[src]
        off = a.av_offset if src == 0 or a.offset_all else 0.0
        fc.append(f"[{n}:v]setpts=PTS-STARTPTS-{off}/TB,scale={W}:{H}:force_original_aspect_ratio=decrease,"
                  f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},format=yuv420p,split={c}" +
                  "".join(f"[v{n}_{j}]" for j in range(c)))
        fc.append(f"[{n}:a]aresample=48000,asplit={c}" + "".join(f"[a{n}_{j}]" for j in range(c)))
    used_j = {src: 0 for src in used}
    cat = []
    fade = 0.012
    for i, s in enumerate(segs):
        n = idx[s["src"]]
        j = used_j[s["src"]]
        used_j[s["src"]] += 1
        st, en = s["start"], s["end"]
        d = en - st
        fc.append(f"[v{n}_{j}]trim={st}:{en},setpts=PTS-STARTPTS[sv{i}]")
        fc.append(f"[a{n}_{j}]atrim={st}:{en},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d={fade},afade=t=out:st={max(0, d-fade)}:d={fade}[sa{i}]")
        cat.append(f"[sv{i}][sa{i}]")
    fc.append("".join(cat) + f"concat=n={len(segs)}:v=1:a=1[v][a]")
    script = a.o + ".filter.txt"
    open(script, "w").write(";\n".join(fc))
    venc = ["-c:v", "libx264", "-preset", "ultrafast", "-crf", "28"] if a.preview else \
           ["-c:v", "libx264", "-preset", "medium", "-crf", "17"]
    cmd = ["ffmpeg", "-v", "error", "-stats", "-y", *inputs, "-/filter_complex", script,
           "-map", "[v]", "-map", "[a]", *venc, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.o]
    subprocess.run(cmd, check=True)
    os.remove(script)
    total = sum(s["end"] - s["start"] for s in segs)
    print(f"rendered {len(segs)} segments, {total:.1f}s -> {a.o}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("words")
    p.add_argument("-o", required=True)
    p.add_argument("--source", help="raw video path to write into keep.json")
    p.add_argument("--max-pause", type=float, default=0.5)
    p.add_argument("--pad", type=float, default=0.08)
    p.add_argument("--drop")
    r = sub.add_parser("render")
    r.add_argument("keep")
    r.add_argument("-o", required=True)
    r.add_argument("--av-offset", type=float, default=0.0)
    r.add_argument("--offset-all", action="store_true", help="apply --av-offset to every source, not just the first")
    r.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    plan(a) if a.cmd == "plan" else render(a)


if __name__ == "__main__":
    main()
