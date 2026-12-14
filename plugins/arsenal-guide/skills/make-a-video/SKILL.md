---
name: make-a-video
description: Start here for ANY video job for this user - ads, promos, book trailers, explainers, Vox/MOX documentary shorts, talking-head reels, TikTok/Reels/Shorts, motion graphics, kinetic typography, animated captions, title cards, 3D scenes, or turning long videos into shorts. Picks the right tools from the user's arsenal (HyperFrames, Remotion, motion-skills, ghost-editor, shorts-maker, edit-kit, GSAP, Three.js, Blender) and the quality bar, before any planning or rendering.
---

# Make a video (router)

Read the `my-toolkit` skill too (rules, voices, free-only, "The creation stack").

## 1. Quality bar first
- Ad, promo, product spot, book trailer: `motion-kit:premium-commercial-style`.
- Explainer, history, Vox/MOX style: `motion-kit:documentary-motion-style`.
- Study the user's references with `video-eyes` before designing.

## 2. Pick the build tool by job
| Job | Use |
|---|---|
| Motion graphics, kinetic type, title cards, animated captions, product/brand spots | **hyperframes** (+ **gsap-skills** for the animation) or **Remotion** (motion-kit). Either is fine; HyperFrames is HTML + GSAP, Remotion is React. |
| Copy a reference video's motion/graphics style | **hyperframes: reverse-any-video**, then restyle |
| Explainer, documentary or history video in a famous channel's style (Vox, Kurzgesagt, Fern, 3Blue1Brown, Johnny Harris...): MOX-type work | **explainer-video** (132 ready styles; `npm install` in the plugin folder first; voice via VoiceStudio) |
| Explainers, animated charts, infographics, lower thirds, B-roll for talking heads | **motion-skills** |
| Raw talking-head phone take to a finished vertical reel | **ghost-editor** (or edit-kit `make-my-video` for the full six-job pipeline) |
| Long video to several shorts with captions | **shorts-maker** |
| Edit real footage end to end (cut, beat map, look, motion, B-roll, sound, check) | **edit-kit: make-my-video** |
| 3D scenes and objects | **threejs-skills** (in HyperFrames/Remotion) or **blender-mcp** (first run its `blender-setup` skill) |
| How motion should feel (timing, easing, choreography) | **lottie-motion-design**, **emil-design** |
| Upscale, cut-outs, depth parallax, slow motion | **free-ai-kit** |
| Voice | VoiceStudio (`my-voice-setup`) |
| Assembly, formats, loudness, exports | **ffmpeg-skill** |

## 3. Sound design is the most important layer
Layered SFX on every cut, move and text pop: **earshot** (custom SFX from words, free), AEJuice library,
Pixabay, Freesound CC0, Sonniss, Openverse audio (commercial licenses only).
Mix to the targets in documentary-motion-style.

## 4. Rules
- Free only. Render locally (never `hyperframes cloud render`; HyperFrames telemetry off).
- Never start creation in Flow or Higgsfield. AI clips only for a shot that can't be built or
  filmed: Wan 2.2 on Kaggle, or the user's free Dreamina credits.
- Fast half-resolution draft of the whole piece first; full quality only after the user's OK.
- If a plugin above isn't installed, say which one and give the one install line:
  `claude plugin install NAME@arsenal`.
