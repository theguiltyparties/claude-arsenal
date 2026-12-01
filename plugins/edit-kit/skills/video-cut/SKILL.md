---
name: video-cut
description: Job 1 of make-my-video. Clean cut of raw talking-head footage. Lines picture up with sound, makes a word-level transcript with free local Whisper, finds mistakes, retakes and pauses, keeps the last clean take of each line, cuts with FFmpeg into a new file, and swaps in re-recorded lines. Use for "cut out my mistakes", "remove the pauses", "clean up my recording", "swap in this new take".
---

# Video cut

Claude can't hear the video; it reads a transcript where every word has its exact time. Then the cut is
simple: find mistakes, retakes and long pauses, keep the last clean take of each line, cut everything
else. The original is never touched.

Read `~/ClaudeWork/video-system/LESSONS.md` (section `## Cut`) first and follow it.

## Tools (free, local)

```bash
WPY=~/ClaudeWork/.ai-tools/whisper-venv/bin/python      # faster-whisper (MIT)
S=<this skill's base directory>/scripts                  # transcribe.py, cut.py
```
If `$WPY` is missing, set it up once (about 1 GB with models):
```bash
python3 -m venv ~/ClaudeWork/.ai-tools/whisper-venv
SSL_CERT_FILE=/etc/ssl/cert.pem ~/ClaudeWork/.ai-tools/whisper-venv/bin/pip install faster-whisper
```
On this Intel iMac the `small` model runs at about 2× real time (a 10-minute video takes about 5 minutes); run
long ones in the background. Use `--model medium` only if names or words come out wrong.

## Steps

**1. Sync check (always, before cutting).** Cameras often record picture slightly behind the sound,
which makes lips look late. Check it on hard consonants (p, b, m) with `eyes`:
```bash
SSL_CERT_FILE=/etc/ssl/cert.pem eyes index raw/<file>
eyes transcript <id> --words --range <a few seconds with "p"/"b"/"m" words>
eyes burst <id> <time of that word> --count 8 --span 0.4      # when do the lips close?
```
If the lips close later than the word's start time, the picture lags; measure by how much (one frame = 0.033 s
at 30 fps). If you can't tell, render 2-second previews at `--av-offset 0`, `0.033`, `0.066` and ask the
user which looks right. Write the offset into `work/cut-notes.md`. Skip only if LESSONS.md says
this camera is in sync.

**2. Transcribe.**
```bash
$WPY $S/transcribe.py raw/<file> work/ --glossary "Claude, <names and product terms the user says>"
```
This writes `work/words.json` and `work/transcript.txt` (numbered lines with times and pauses).

**3. Find retakes and mistakes (your judgment).** Read `transcript.txt`. A retake is the same line said
again because the first try went wrong. Keep the **last clean** take, and drop earlier tries, false starts,
"um, let me start again", stumbles, and off-camera chatter at start and end. Write the time ranges to
drop in `work/drops.txt`, one per line with the reason:
```
0:03.10-0:09.80   # L2 first try of the opening line
1:12.40-1:13.05   # stumble "the the"
```

**4. Plan and render.**
```bash
python3 $S/cut.py plan work/words.json -o work/keep.json --source raw/<file> --drop work/drops.txt --max-pause 0.5
python3 $S/cut.py render work/keep.json -o work/cut_preview.mp4 --av-offset <s> --preview
```
`--max-pause 0.5` removes any silence longer than half a second. Use 0.3 for fast Shorts, and 0.7 for calmer long-form if
LESSONS.md says so.

**5. Verify before showing.** Re-transcribe the preview (`--model base` is fine) and check that
the dropped lines are gone, no word is chopped, and no line is said twice. Spot-check 2–3 cut points with
`eyes frames` so there are no jarring jumps mid-gesture.

**6. Show the user**: before and after length, how many retakes and pauses were removed, and the list of
dropped lines in plain words. On OK, render the final: `cut.py render ... -o work/cut.mp4` (no `--preview`).

## Swapping in a re-recorded line

If one line is wrong (a price changed), don't re-record the video. Transcribe the pickup recording, add
it as a second source in `keep.json`, and replace that line's segment:
```json
{"sources": ["/abs/raw.mov", "/abs/pickup.mov"],
 "segments": [ ..., {"src": 1, "start": 0.42, "end": 3.10, "note": "new take of L12"}, ... ]}
```
Render again. The pickup is scaled to match the main camera; mention any visible lighting or framing
difference to the user.
