---
name: video-motion
description: Job 4 of make-my-video. Builds and animates the graphics from the beat map in the saved look. First a storyboard of stills on the real frames for approval, then motion learned from reference clips, then one animated graphic, then the rest in parallel, reusing the graphics library. Uses free Remotion. Use for "build the graphics", "animate the graphics", "make the motion graphics".
---

# Motion

Fixing a graphic that's already animated means rebuilding and re-rendering it. So approve **stills
first**, then motion.

Read `~/ClaudeWork/video-system/LESSONS.md` (`## Motion`), the design system, and `work/beat-map.md` first.
Tooling: **Remotion** (free for individuals; see the `remotion-*` skills). HeyGen's open-source
HyperFrames is an alternative; use it only if the user asks.

## 1. Storyboard (stills)
For every beat with a graphic, render a still of the graphic **on the real frame of the cut** at the
moment it appears, with the spoken words written underneath. Put them in `work/stills/storyboard-NN.png` and
show them as a set. Look for and report:
- a graphic covering the face (people lean, so check the actual frame, not a guess)
- text running off the edge or into platform UI zones
- a number or list count that doesn't match what's said
Fix on stills. It takes seconds there.

## 2. Motion style
Ask for 2–4 short clips of motion they like (or reuse the design system's motion section). Describe it
(easing, duration, direction, overshoot or not) and add it to the design system. If they give nothing, use:
**a graphic fades in or slides ~24 px once, 0.4–0.6 s ease-out, landing just before the matching word;
exits with a quick fade. No bounce.** Left alone, Claude defaults to fast and bouncy, which looks cheap.

## 3. Check the library first
Look in `~/ClaudeWork/video-system/graphics-library/INDEX.md`. Adapt an existing component with small
changes whenever one fits. That's faster and uses far fewer tokens. Build new only when nothing fits.

## 4. One first, then the rest
Build **one** graphic as a Remotion composition reading the design tokens, render it over the cut
(`--preview` quality / low CRF is fine) and show it. On OK, build the rest **in parallel with subagents**,
one graphic each, all following the approved one as the template.

Each graphic is rendered with an alpha channel (ProRes 4444 `.mov`) or composed directly in a Remotion
project that has the cut as a background `<OffthreadVideo>`. The second option is simpler and keeps timing exact.
Timing comes from `words.json`: in-point = key word start − 0.15 s.

## 5. Save what's approved
Copy every approved component into `graphics-library/` with a line in `INDEX.md`:
`big-number-roll.tsx (counts up digit by digit, accent color, 1.2 s, used in <video>)`.

Stop and show the full render with graphics before moving on.
