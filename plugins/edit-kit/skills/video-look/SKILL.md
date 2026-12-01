---
name: video-look
description: Job 3 of make-my-video. Turns 2–4 screenshots of designs the user loves into a saved design system (one accent color, two fonts, spacing, card style, motion) that every graphic in every video reads, then proves it with 3 test stills on real frames. Use for "make my graphics look like this", "set up my look", "my graphics look generic", "save this style".
---

# Look (design system)

AI graphics look generic and don't match each other because Claude has never seen what the user thinks
looks good. Fix it by showing, not describing.

Read `~/ClaudeWork/video-system/LESSONS.md` (`## Look`) first. If a design system already exists in
`~/ClaudeWork/video-system/design-systems/` and the user wants the same look, reuse it and skip to step 4.

## Steps

1. **Get references.** Ask for 2–4 screenshots of designs they love (Pinterest, Dribbble, any site,
   other videos). Read each image.
2. **Describe before building.** Say in plain words what you see: colors (with hex guesses), font
   style (serif or sans, weight, case), shapes (glass panels, flat cards, rounded corners), mood, spacing.
   Wait for corrections. Fixing one sentence now is much cheaper than rebuilding graphics.
3. **Save the design system** to `~/ClaudeWork/video-system/design-systems/<name>.md`:
   - background and surface colors, **one** accent color, text colors (hex)
   - **two** fonts (headline + body), free fonts only (Google Fonts or already on the Mac), with weights and sizes
     for 1080p and for 1080×1920
   - spacing scale, corner radius, shadow or glass recipe, safe margins (keep clear of the face and of
     platform UI on vertical video: bottom 20%, right 12%)
   - motion: left empty until `video-motion` fills it
   Also write it as `tokens.json` next to it so Remotion components can import it.
4. **Test it.** Make 3 stills on real frames from the cut, using Remotion `npx remotion still` (or
   HTML screenshots): **a title, a big number, a list of three**. Save them to `work/stills/look-test-*.png`
   and show them.
5. **Iterate one note at a time.** "Too basic" means ask for, or look at, another reference rather than guessing.
   Every graphic is fixed by changing the design-system file, never by hand-editing one graphic.

The user can keep several looks (e.g. `calm-green`, `bold-shorts`). Record which one this video uses
in `work/cut-notes.md`.
