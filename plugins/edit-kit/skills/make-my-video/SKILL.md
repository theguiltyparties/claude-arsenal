---
name: make-my-video
description: Edit a talking-to-camera recording into a finished video (YouTube long-form, Shorts, Reels, TikTok) in six small jobs, cut, beat map, look, motion, B-roll/effects/sound, check, stopping for the user's OK after each one. Free tools only. Use when the user says "make my video", "edit this recording", "turn my raw footage into a video", or hands over raw talking-head footage to be edited.
---

# Make my video

Never edit a whole video in one go. One big prompt asks for six jobs at once, and when the result is
wrong nobody can tell which job went wrong. Run the six jobs below **in order, one at a time**, show the
result of each, and **stop for the user's OK** before the next. Nothing gets built on top of a mistake
the user hasn't seen.

The user is not technical. Do the work yourself, explain results in plain words, never ask them to
open a timeline or a terminal. Free tools only, except Higgsfield for AI B-roll clips (cost shown first).

## Before anything: folders and lessons

```
~/ClaudeWork/video-system/            shared across every video (create if missing)
  LESSONS.md                          rules learned from the user's notes; READ IT FIRST, every job
  design-systems/<name>.md            saved looks (colors, fonts, spacing, motion)
  graphics-library/                   graphics the user approved, to reuse
  effects/                            ready-made effect components (text behind head, cards, number roll...)
~/ClaudeWork/videos/<slug>/           one folder per video
  raw/        the user's original files, never modified, never overwritten
  work/       transcripts, keep.json, beat-map.md, stills/, graphics/, broll/, renders
  out/        finished files
```

Copy (don't move) the raw footage into `raw/`, or reference it by absolute path if it is huge.
Create `LESSONS.md` with a heading if it doesn't exist. Every job starts by reading it and obeying it.

## The six jobs

| # | Job | Skill | Stop and show the user |
|---|-----|-------|------------------------|
| 1 | **Cut**: sync picture to sound, remove mistakes, retakes, long pauses | `video-cut` | the cut video + what was removed |
| 2 | **Beat map**: which moments get a graphic, and why | `video-beat-map` | the beat map table |
| 3 | **Look**: colors, fonts, spacing from screenshots the user likes | `video-look` | 3 test stills on real frames |
| 4 | **Motion**: storyboard stills, then animate (one first, then the rest) | `video-motion` | storyboard, then first graphic, then all |
| 5 | **B-roll, effects, sound** | `video-broll-sound` | B-roll list, then the mixed render |
| 6 | **Check**: watch the finished video frame by frame, fix, learn | `video-check` | problems found + fixes |

Each job also works alone. If the user only wants clean cuts, stop after job 1.

For a vertical Short/Reel/TikTok from the same footage, do the cut once, then reframe to 9:16
(keep the face centred, subject-aware crop) before job 2, and make vertical graphics in jobs 3–4.
For explainer-style work the user wants to look Vox/MOX quality, also read `documentary-motion-style`.

## Rules that apply to every job

- **One small job at a time, one note at a time.** If the user gives several notes, apply them one by one
  so it's clear which change helped.
- **Build one, check, then build the rest.** A mistake in one graphic is one fix; in six it's six.
- **Scripts for anything that runs the same way every time** (transcribe, cut, sound mix): they cost no
  tokens. Judgment (which take to keep, which beat gets a graphic) stays with Claude. Taste (does
  it look premium) stays with the user.
- **Reuse before building.** Before making any graphic, look in `graphics-library/` and adapt what fits.
  Save every approved graphic there with a one-line description in `graphics-library/INDEX.md`.
- **Every note becomes a rule.** When the user corrects something: fix it, then add a short rule to
  `LESSONS.md` under the right job heading (e.g. `## Cut`, `## Motion`) so it never happens again.
  Tell the user which rule you added.
- **Previews before finals.** Use fast preview renders while iterating, and a full-quality render once approved.
- **Tell the user what you can't check.** You can't hear: ask them to listen once with headphones
  before publishing. Colors, fonts and taste are theirs to choose.

## Finishing

Final file goes to `out/`. Export settings: H.264, high quality (CRF ~17), AAC 192k, audio at -14 LUFS,
true peak -1 dB. YouTube long-form is 16:9 at the source resolution, Shorts/Reels/TikTok are 1080×1920.
Tell the user where the file is and what was done, in a few lines.
