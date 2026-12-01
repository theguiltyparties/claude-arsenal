---
name: video-beat-map
description: Job 2 of make-my-video. Plans where graphics go before any are built. Splits the cut video into beats and marks each as face only, small graphic, or full-screen graphic, with a reason, so the video doesn't look cheap and busy. Use for "plan the graphics", "where should graphics go", "make a beat map".
---

# Beat map

Asked to "add graphics", Claude puts something on almost every line. Then nothing stands out and the
video looks cheap and busy. So plan first, build nothing yet.

Read `~/ClaudeWork/video-system/LESSONS.md` (`## Beat map`) first.

## Input
The approved cut (`work/cut.mp4`). Transcribe it again so the times match the cut, not the raw footage:
```bash
~/ClaudeWork/.ai-tools/whisper-venv/bin/python <video-cut skill dir>/scripts/transcribe.py work/cut.mp4 work/cut-tx/
```

## The rule
A beat gets a graphic **only** if the speaker says
- a **number** (price, percent, count, time),
- a **list** (three steps, two options), or
- something the viewer can **picture** (a place, a product, a website, a before/after).

Everything else stays on the face. Aim for graphics on screen roughly a quarter of the time (the user can
change this in LESSONS.md). Fewer, calmer graphics feel more premium and are easier to follow.

Three kinds of beat:
- **Face**: just the speaker.
- **Small**: a graphic beside or over part of the frame, the face stays visible.
- **Full**: a full-screen graphic, B-roll or screen recording, while the voice continues.

## Output: `work/beat-map.md`

| # | Time (in cut) | Words | View | Graphic idea | Reason | B-roll? |
|---|---|---|---|---|---|---|
| 1 | 0:00–0:07 | "If you've been asking..." | Face | none | hook, eye contact | |
| 2 | 0:07–0:12 | "...three free tools" | Small | 3 numbered chips | says a list of 3 | |
| 3 | 0:25–0:31 | "a coffee bar at 6 a.m." | Full | none | picturable | stock: coffee bar morning |

Put the time the graphic should land **just before the key word** (use word times from `words.json`).

## Checks before showing the user
- **Every number said matches the number shown.** If they say "three steps", the graphic has exactly three.
  A mismatch makes viewers distrust the whole video.
- No two full-screen beats back to back unless the user asked for that.
- The hook (first 3–5 s) is face unless the user prefers otherwise.
- Report the share of time with graphics (e.g. "graphics 24% of the time, face 76%").

Stop and show the table. Apply the user's notes one at a time.
