---
name: video-check
description: Job 6 of make-my-video. Claude actually watches the finished video frame by frame with eyes in two passes, motion then speaker, fixes only the broken seconds, and turns every user note into a rule in LESSONS.md so the mistake never comes back. Use for "check my video", "does this look good", "QA the edit", and whenever the user gives a correction on an edit.
---

# Check

Asked "does this look good?", Claude says yes without having watched anything; it only read the files
that made the video. So watch it.

## Index the render
```bash
SSL_CERT_FILE=/etc/ssl/cert.pem eyes index work/<render>.mp4 --force
```
Read `overview.md`, view every overview sheet and the shot sheets.

## Pass 1: motion
Look only for:
- a graphic that plays twice, or appears and disappears and reappears
- a graphic that flashes by too fast to read (on screen < ~1 s per 3 words of text)
- text that appears **after** the word was said (compare graphic in-points to `words.json`)
- a graphic that pops on instead of fading or sliding (use `eyes burst <id> <t> --count 8 --span 0.5`)
- numbers on screen that don't match numbers said

## Pass 2: the speaker
Look only for:
- a graphic covering the face or eyes
- a word or line said twice (search the render's transcript for repeated phrases)
- lips not matching the voice (`eyes burst` on p/b/m words)
- jump cuts that land mid-blink or mid-gesture and look jarring

Two passes because hunting for everything at once is how things get missed. Zoom (`crop`, `burst`)
before claiming a problem. Cite each one with a timestamp and a frame.

## Fix narrowly
Fix only the broken part. Re-render that graphic or that second and leave everything else identical.
Re-index and re-check just that moment.

## Learn from every note
When the user (or a check) finds a mistake: **fix it, then add a one-line rule to
`~/ClaudeWork/video-system/LESSONS.md` under the job that caused it**, e.g.
`## Motion: full-screen graphics always fade in over 0.3 s, never pop.` Say which rule you added.
Rules the user confirms over several videos can be moved into the skill files of the `edit-kit`
plugin (claude-arsenal repo); ask first.

## Limits to tell the user
- The check only sees pictures. It can't hear a bad sound, so they should listen once with headphones.
- Brand colors, fonts and taste are theirs to call.
- A first video made this way will have some mistakes. The point is knowing which job made each one,
  so only that step gets redone.
