---
name: video-broll-sound
description: Job 5 of make-my-video. Adds B-roll for every picturable line (free stock, screen recordings of real websites, AI clips only as a last resort), effects described by feel (text behind the head, cards flying out, keyword captions, number roll-ups), and a free sound pass (voice cleanup, quiet sound effects only on graphic arrivals, ducked music, -14 LUFS). Use for "add B-roll", "add effects", "add music", "clean up my voice", "fix the sound".
---

# B-roll, effects, sound

Read `~/ClaudeWork/video-system/LESSONS.md` (`## B-roll`, `## Effects`, `## Sound`) first. Free only.

## B-roll
From `work/beat-map.md`, list every line that names something the viewer can picture. For each, pick a
source in this order:
1. **The user's own footage or photos**: ask if they have any.
2. **A real website they name**: record it in the browser (Claude's built-in browser): scroll slowly to
   the part they talk about, zoom in, draw a box around it with a short label in the design system's style.
   Viewers want to see the exact page.
3. **Free stock**: Pexels or Pixabay video (free licence, no attribution needed). Search, show the
   choices, download only what the user approves. Note the source URL in `work/broll/SOURCES.md`.
4. **AI clip with Higgsfield** when nothing real can show it (e.g. "my business growing every month").
   The user allows Higgsfield, but it spends their credits: write a Higgsfield prompt for each line, show
   the list **and the expected cost** before making anything, then make **one** clip first to check.
   (The Higgsfield connector can't generate; the user runs the prompts on higgsfield.ai, or Claude does it
   in the browser on their OK. Use `ai-video-prompt-writer` for the prompts.) One or two AI clips per
   video feel better than one on every line. If a real clip fits, use it: it costs nothing and looks real.

Place B-roll so the voice continues underneath. Cut on the beat-map times, fade or cut in on a word.
`free-ai-kit:local-ai-tools` helps with upscaling small clips or making smooth slow motion.

## Effects (describe the feel; no effect names needed)
Ready-made ones live in `~/ClaudeWork/video-system/effects/`. Build each once in Remotion, save it there, and reuse it:
- **Text behind the head**: big words on the wall, the speaker in front (cut-out with rembg from
  `free-ai-kit`, per frame or with a matte).
- **Cards fly out from behind** the speaker, one per listed item, landing on each word.
- **Keyword captions**: captions on key words only, not every word (see `remotion-captions`).
- **Number roll-up**: a big number counting digit by digit.
- Gentle punch-in (scale 1.0 → 1.08) on emphasis lines, to break up a static frame.
Use effects sparingly. They're there to keep the eye awake, not to decorate every line.

## Sound (free replacement for Auphonic)
```bash
S=<this skill's base directory>/scripts
python3 $S/sound.py work/with-graphics.mp4 -o work/mixed.mp4 \
    --music <bed.mp3> --music-db -22 --sfx work/sfx.json --target -14
```
- Voice: high-pass, denoise, gentle compression, de-ess (`--denoise 6–20`, default 12; lower it if the voice
  sounds watery).
- **Sound effects only when a graphic arrives**, everything else silent. `work/sfx.json`
  lists `{"file","at","db"}`, with `at` ≈ graphic in-point − 0.05 s and around −18 dB. If you can pick out a
  sound effect while the speaker talks, it's too loud. The viewer should feel it, not notice it.
- Music ducks automatically under the voice. Use royalty-free music only (YouTube Audio Library, Pixabay
  Music, or the user's own). Note the source.
- Final loudness −14 LUFS, true peak −1 dB, which suits YouTube, Instagram and TikTok.

**You can't hear.** After the mix, tell the user to listen once with headphones, and report the measured
LUFS. Stop and show the render.
