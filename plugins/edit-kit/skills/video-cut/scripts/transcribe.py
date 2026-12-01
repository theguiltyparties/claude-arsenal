#!/usr/bin/env python3
"""Word-level transcript of a video or audio file with faster-whisper (free, local, CPU).

Usage:
  WPY=~/ClaudeWork/.ai-tools/whisper-venv/bin/python
  $WPY transcribe.py INPUT OUTDIR [--model small] [--lang en] [--glossary "Name, Term"]

Writes into OUTDIR:
  words.json       [{"w": "hello", "start": 1.23, "end": 1.51}, ...]
  transcript.txt   one numbered line per phrase with times, pauses marked, for reading
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

os.environ.setdefault("SSL_CERT_FILE", "/etc/ssl/cert.pem")
os.environ.setdefault("REQUESTS_CA_BUNDLE", "/etc/ssl/cert.pem")
os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")

MODEL_DIR = os.path.expanduser("~/ClaudeWork/.ai-tools/models/whisper")


def fmt(t):
    m, s = divmod(t, 60)
    return f"{int(m):02d}:{s:05.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("outdir")
    ap.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3 (bigger = slower, more accurate)")
    ap.add_argument("--lang", default=None)
    ap.add_argument("--glossary", default="", help="names and terms the speaker uses, comma separated")
    ap.add_argument("--line-gap", type=float, default=0.35, help="start a new transcript line after a pause this long")
    a = ap.parse_args()

    os.makedirs(a.outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.input, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)

        from faster_whisper import WhisperModel
        model = WhisperModel(a.model, device="cpu", compute_type="int8", download_root=MODEL_DIR)
        segs, info = model.transcribe(
            wav,
            language=a.lang,
            word_timestamps=True,
            vad_filter=False,  # keep every word, including false starts we want to find
            condition_on_previous_text=False,  # stops whisper from "cleaning up" repeated retakes
            initial_prompt=(a.glossary or None),
        )
        words, shown = [], 0.0
        for s in segs:
            for w in s.words or []:
                words.append({"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
            if s.end - shown >= 60:
                shown = s.end
                print(f"{fmt(s.end)} of {fmt(info.duration)} transcribed", file=sys.stderr, flush=True)

    with open(os.path.join(a.outdir, "words.json"), "w") as f:
        json.dump(words, f, indent=0)

    # Readable transcript: a new numbered line after each pause, pause lengths shown.
    lines, cur = [], []
    for i, w in enumerate(words):
        if cur and w["start"] - cur[-1]["end"] >= a.line_gap:
            lines.append(cur)
            cur = []
        cur.append(w)
    if cur:
        lines.append(cur)
    out = [f"# {os.path.basename(a.input)}  language={info.language}  words={len(words)}",
           "# L<n> start-end  text      (pause Xs) = silence before the next line", ""]
    for n, ln in enumerate(lines, 1):
        text = " ".join(w["w"] for w in ln)
        out.append(f"L{n} {fmt(ln[0]['start'])}-{fmt(ln[-1]['end'])}  {text}")
        if n < len(lines):
            gap = lines[n][0]["start"] - ln[-1]["end"]
            if gap >= 0.5:
                out.append(f"    (pause {gap:.1f}s)")
    with open(os.path.join(a.outdir, "transcript.txt"), "w") as f:
        f.write("\n".join(out) + "\n")
    print(f"words.json + transcript.txt written to {a.outdir} ({len(words)} words, {len(lines)} lines)")


if __name__ == "__main__":
    main()
