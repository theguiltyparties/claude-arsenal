#!/usr/bin/env python3
"""Free sound pass with FFmpeg: voice cleanup, sound effects, ducked music, final loudness.

  python3 sound.py IN.mp4 -o OUT.mp4 [--music bed.mp3 --music-db -22] [--sfx sfx.json]
                   [--target -14] [--no-clean] [--denoise 12]

  sfx.json: [{"file": "/abs/whoosh.wav", "at": 12.40, "db": -18}, ...]
            "at" = seconds in IN.mp4, put it ~0.05 s before the graphic lands.

Voice chain (replaces paid Auphonic): high-pass 80 Hz, FFT denoise, gentle compression,
de-ess. Music is ducked under the voice with a sidechain compressor. The whole mix is
normalised to --target LUFS (-14 works for YouTube, Instagram, TikTok), true peak -1 dB.
Video is copied untouched.
"""
import argparse
import json
import subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("-o", required=True)
    ap.add_argument("--music")
    ap.add_argument("--music-db", type=float, default=-22.0, help="music level before ducking")
    ap.add_argument("--sfx")
    ap.add_argument("--target", type=float, default=-14.0)
    ap.add_argument("--no-clean", action="store_true")
    ap.add_argument("--denoise", type=float, default=12.0, help="noise reduction in dB (afftdn nr)")
    a = ap.parse_args()

    inputs = ["-i", a.input]
    fc = []
    voice = "[0:a]aresample=48000"
    if not a.no_clean:
        voice += (f",highpass=f=80,afftdn=nr={a.denoise}:nf=-45,"
                  "acompressor=threshold=-20dB:ratio=3:attack=10:release=150:makeup=3,"
                  "deesser=i=0.3")
    fc.append(voice + ",asplit=2[vox][key]")
    mix = ["[vox]"]
    n = 1
    if a.music:
        inputs += ["-stream_loop", "-1", "-i", a.music]
        fc.append(f"[{n}:a]aresample=48000,volume={a.music_db}dB[mus]")
        fc.append("[mus][key]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[ducked]")
        mix.append("[ducked]")
        n += 1
    else:
        fc.append("[key]anullsink")
    if a.sfx:
        for i, s in enumerate(json.load(open(a.sfx))):
            inputs += ["-i", s["file"]]
            ms = int(round(s["at"] * 1000))
            fc.append(f"[{n}:a]aresample=48000,volume={s.get('db', -18)}dB,adelay={ms}|{ms}[sfx{i}]")
            mix.append(f"[sfx{i}]")
            n += 1
    fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,"
              f"loudnorm=I={a.target}:TP=-1:LRA=11,aresample=48000[out]")
    cmd = ["ffmpeg", "-v", "error", "-stats", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "0:v?", "-map", "[out]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
           "-shortest", "-movflags", "+faststart", a.o]
    subprocess.run(cmd, check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.o, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    summ = [l.strip() for l in r.stderr.splitlines() if l.strip().startswith(("I:", "True peak", "Peak:"))]
    print(f"-> {a.o}  " + " ".join(summ[-2:]))


if __name__ == "__main__":
    main()
