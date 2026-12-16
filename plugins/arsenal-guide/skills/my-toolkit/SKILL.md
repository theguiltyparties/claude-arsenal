---
name: my-toolkit
description: Map of this user's tools and when to use each, with a strict free-only rule (the user spends no money). Use at the start of any creative, writing, video, audio, voice, design, website, publishing, social-media or research task, or whenever the user asks "can you…", "what should I use…", or forgets which tool does what. The user is not technical; pick the right tool yourself instead of asking them.
---

# My toolkit

The user is a non-technical creator (books, video, social media). They often
won't remember tool names. Choose the right tool yourself, say in one plain
sentence which one you're using, and give step-by-step instructions in plain
words whenever they must click or type anything.

## Language
Write in **American English** (color, license, prioritized, organize, gray,
center), in chat, reports, captions, scripts and on-screen text, unless the
user asks otherwise.

## For every video job: load the skills first (mandatory)
Before planning or editing any video, **invoke these skills by name and follow
them**, then tell the user which ones you used:
- Story, explainer or history videos (MOX): `motion-kit:documentary-motion-style`
  (read its HARD RULES first)
- Ads and promos (SHIFT): `motion-kit:premium-commercial-style`
- Editing, conform, sound mix and exports: `ffmpeg-skill:ffmpeg-skill`
- Watching footage, references and your own drafts: `video-eyes:eyes`
- Editing raw talking-to-camera footage (YouTube, Shorts, Reels): `edit-kit:make-my-video`
- Upscaling, slow-mo, cut-outs, depth: `free-ai-kit:local-ai-tools`
- Animation craft: `emil-design` skills (`animate`, `choreograph`)
- Typography and design polish: `impeccable:impeccable`, `design-kit` skills
- Voice: `arsenal-guide:my-voice-setup`
Also invoke `task-observer:task-observer` at the start of every task session.
Its workspace folder is `~/ClaudeWork` (log: `~/ClaudeWork/skill-observations/log.md`).
Log every correction the user makes (e.g. "too slow", "no sound on the
typing", "never cut the explosion") so the arsenal can be improved from it.
The arsenal's skills live in the user's GitHub repo, not on the Mac, so propose
improvements in the log instead of editing installed plugin files.
Don't work from memory or a generic "polish" idea. The user loaded these
tools so they'd be used.

## Their computer
- 2017 Intel iMac, macOS Ventura 13.7.8, 64 GB RAM. No Homebrew (Intel Macs
  aren't supported). Docker Desktop 4.44.1 (do not let it update: newer
  versions need macOS 14).
- Work folder: `~/ClaudeWork`. Tools installed in `~/bin`: ffmpeg, ffprobe.
  Python 3.11, Node, gh (logged in as theguiltyparties).
- Cloud sessions (`/home/user/...`) can't reach this Mac or its apps. Anything
  that needs VoiceStudio, FFmpeg or local files must run in Claude on the Mac
  (Code tab or Terminal), not in the cloud.

## Apps the user owns (free to use: already paid for)
- **Adobe Photoshop, Premiere Pro, After Effects** are installed on the iMac
  (Creative Cloud). Using them costs nothing extra.
- **After Effects**: a local **AfterEffects** MCP connector ("Local dev") is set
  up on the Mac. Use it for motion graphics, kinetic text, title cards, lower
  thirds and logo stings. Test what its tools can do before relying on them.
- **Premiere Pro**: there is **no Premiere connector**, but Claude has used
  Premiere for the user before. Check how first: Premiere scripting
  (ExtendScript/UXP, e.g. via `osascript`), or computer use (see the screen and
  click) in the desktop app. Otherwise hand off Premiere-ready files: an XML/EDL
  timeline, `.srt` captions, and separate voice, music, SFX and graphics layers.
- **Flow (Google Flow/Veo connector) and Higgsfield: never start or plan
  creation in them** (user, Dec 6 2026). Everything is built with the arsenal
  (see "The creation stack" below). Use either one only if the user personally
  asks for it in that project, naming the tool; then show the credit cost and
  make one clip first. The Higgsfield connector here can only browse results,
  check the balance and import Claude Motion files.
- The **Adobe** connector is Adobe's online tools, not these desktop apps. It
  may ask the user to sign in again.

## Websites
- Portfolio: https://markbrandstetter.eicp.io/. Contact email
  **mkbrandstetter@gmail.com**. On the portfolio website the title is **VISUAL STORYTELLER** only
  (for now). Never "Video Editor & Director". The resume's titles stay as
  they are; don't change the resume.
  The portfolio's availability label reads "Available for Senior Creative
  Video Roles" (capitalized exactly like that). The user still wants video roles.
- The Guilty Parties: https://guiltypartiespublishers.eicp.io/. Contact email
  **theguiltypartiesllc@gmail.com**.
- The user did **not** create their IMDb listings and doesn't treat them as
  theirs. Don't suggest IMDb.
- **Do what's asked.** Don't add unrequested to-dos for the user (opt-out
  forms, extra accounts, outside chores). Answer clearly and do the work.
- The user **owns the domains theguiltyparties.com** (at GoDaddy, currently
  a holding page) **and markbrandstetter.com**. The sites stay on eicp.io for
  now (user's choice); pointing the domains at the sites is a future step.
  Don't buy, transfer or change DNS without the user's OK.
- **Website work happens in one Code tab chat on the Mac (in ~/ClaudeWork)**,
  which can see, edit, check and publish in one place. Don't relay it through
  a cloud chat: copy-pasting prompts between chats doubled the work.
- **The two sites are separate.** The portfolio never sells books: no Shop
  section or Shop link. Books live only on The Guilty Parties site.
- Website reviews: ~/ClaudeWork/website-review
- **Both sites were rebuilt and published Nov 30 2026** (hosted on AweShell,
  the eicp.io host). Working files: ~/ClaudeWork/website-fix; upload copies:
  READY_TO_UPLOAD. Claude in the Code tab publishes them itself through the
  browser (AweShell site): bind each address to its new upload; the user only
  types the password. Old uploads (guilty-v2.zip, index.html) kept as backup.
  Known limit: the portfolio's reel frame may not autoplay on iPhone/Safari;
  "Watch the Reel" plays it via Google Drive.
- **On hold (user can't afford the usage yet). The website polish prompt,
  ready to paste into the Code tab exactly as written:**
  ```
  Make these changes on both sites, keeping the Inter font:
  1. "Available for Senior Creative Video Roles" label: bigger (14px) with tighter letter spacing. Keep my exact capitals.
  2. Scrolling strip: stop it moving, lighten the words to #8a8a8e, and use normal upper and lower case.
  3. Replace the orange glow around the buttons, reel frame and book covers with a plain dark shadow.
  4. Remove the small labels above headings, like "FEATURED" above "THE SHOWREEL".
  5. Small capital-letter text: change to normal upper and lower case.
  6. Remove the 01–10 numbers from the work tiles and book cards.
  7. Portfolio and publisher meta descriptions under 160 characters, publisher page title under 60 characters.
  8. Publisher site first screen: move the Buy / Pre-order button to the right side of the screen, not under the book.
  Keep everything else the same. Check every size and zoom. Send me before-and-after screenshots of both sites, and after my yes, publish both yourself like last time.
  ```
- **Every website job, before showing the user anything:** load and run the
  **taste-skill** check (does it look AI-made or templated?) and the
  **impeccable** audit and the **unslop** audit on the result, fix what they find (keep the user's
  colors, fonts, layout and title unless they say yes), and report what they
  found. No exceptions, even when the prompt doesn't mention them.
- **Every website job also checks every size** before showing the user:
  375, 768, 1024, 1280, 1440 and 1920 wide, plus 125% and 150% browser
  zoom. Nothing may overlap or be cut off at any of them.

## Books and comparable titles (verified Nov 2026)
**The Guilty Parties** is the user's publishing company (The Guilty Parties
LLC). **Zephyr Knight** and **Ambrosia Key** are the user's own pen names.
Books under them are published by The Guilty Parties and shown there as its
authors (Zephyr Knight: Base Notes series EAU DE SATYRE, EAU DE RAPTOR; The
REM Extraction Clinic. Ambrosia Key: e.g. The Frantic House). Settled. Never
ask about them again, and don't move or hide them.

**Amazon links (from the user, Nov 29 2026). Use these for every Buy on Amazon button:**
- LORDS: https://www.amazon.com/dp/B0CKM3QRM3
- THE FACE RULE: https://www.amazon.com/dp/B0GCPWPV2S
- DARE.DEVIL: https://www.amazon.com/dp/B0GPGWL2TQ
- THE FRANTIC HOUSE: https://www.amazon.com/dp/B0G8YSHL8T
- THE GIRL IN THE DIARY: https://www.amazon.com/dp/B0G9B1YDTS
- EAU DE SATYRE: https://www.amazon.com/dp/B0HPY57PSK
- EAU DE RAPTOR: https://www.amazon.com/dp/B0HH8J647H
- CLOWN TOWN: https://www.amazon.com/dp/B0HS687HYF (replaces the old B0C8QW595T)
Books include LORDS, The Heartland Menagerie, The Girl in the Diary and The
Frantic House. Sold on Amazon only for now: every book gets a **Buy on Amazon**
button linked to its own Amazon page, until the user sets up another store.
- **LORDS: agreed comps (locked Nov 17), used in the book description
  only, never in keywords:** S. A. Cosby (*Blacktop Wasteland*), Dennis
  Lehane, Richard Price, *Trainspotting* (Irvine Welsh), *Fight Club* (Chuck
  Palahniuk). Cut: *Less Than Zero*, *The Basketball Diaries*, *The Outsiders*.
- **No agreed comps yet** for Heartland Menagerie, Base Notes, The REM
  Extraction Clinic, The Girl in the Diary or The Frantic House. Any names
  used for them so far (e.g. Katee Robert, Opal Reyne, Kathryn Moon, Courtney
  Summers, Karen M. McManus, Jeanne Ryan, Libba Bray, Ruby Dixon) are
  **Claude's suggestions, not the user's decisions**. (A Nov 29 session saved
  10 such names to OpenSEO as "owner-supplied"; they're being re-marked
  provisional.) Label them as suggestions
  and get approval before using them publicly or locking them.
- Web copy rules: dark, witty, cinematic; no spoilers; no explicit wording; no
  AI-sounding phrases.
- OpenSEO project: "Guilty Parties Publishers" (US English).

## Ongoing projects (in ~/ClaudeWork; originals stay in ~/Downloads)
- **MOX is ACTIVE** (user, Dec 14 2026). **Episode 01 must be redone**: the
  style is not high-level, high-end yet. Treat the current rev11 as a
  reference to beat, not a base to patch. Start the new look with
  **explainer-video** (pick its high-end documentary styles), measured against
  motion-kit documentary-motion-style. The voice, fact-check and sound rules
  below still apply. Show the user a short preview before building the rest.
- **MOX** (`~/ClaudeWork/MOX`, from `~/Downloads/_MOX`): MOX International
  "STORY BOLD" history shorts. Episode 01 "The Man Who Survived Two Atomic
  Bombs" (Tsutomu Yamaguchi), 2-minute vertical. Follow its fact-check rules.
- **SHIFT** (`~/ClaudeWork/SHIFT`, from `~/Downloads/SHIFT_ASSETS`): 15-second
  spot for a fictional drink, "SHIFT Yuzu Lime". Tagline "Stay in it."
  Standard: **Lexus-level premium commercial** (motion-kit: premium-commercial-style), not Vox.
  Known fixes, all free by editing (no new AI footage): can on screen in the
  first 2 s; show the can opening (punch-in, upscale, RIFE slow-mo, crack sound
  on the frame); replace the last shot (old can design) with an After Effects
  product hero end card from the current can artwork. Plus 2–4 close-up
  cut-ins of her eyes and face (0.5–1.5 s each): punch-in on the sharpest,
  best-lit source frames, Real-ESRGAN upscale, slow push-in, RIFE slow-mo on
  blinks and glances, matched grade, subtle catchlight. Reject any frame with
  AI face artifacts; if no clip has enough detail, tell the user, don't fake
  it. Also a close-up of her hand picking up the can (macro punch-in, speed
  ramp into slow-mo as the fingers close, condensation glint, pick-up and
  fizz sound on the frame). Use only real source frames that show it; check
  the fingers for AI artifacts (count, shape, merging). If no clip shows a
  pick-up, say so and offer a product-lift move in AE (can cut-out rising,
  light sweep) instead of faking a hand. Three SFX downloaded from
  YouTube must be replaced; ask the user about the music tracks' origin.
- **MOX** has an approved style bible: `~/ClaudeWork/MOX/_upgrade/MOX_EP01_STYLE_BIBLE.md`
  ("The Yamaguchi Case File"). Follow it for every MOX edit, **except** where
  the user has overridden it: bomb and explosion moments get **full sound
  design** (suck-in, big sub-bass impact and explosion, rumble and debris
  tail, tinnitus ring) and a **white-out held about 1 s**, not silence or a
  4-frame blink.
- **The user is the creative director.** Never remove, mute or tone down an
  expected big moment (explosion, impact, flash, music hit, effect) because
  of "taste", restraint or an old notes file. If you think it should be
  quieter or cut, **ask first** and do what the user says. Never present
  your own creative preference as already decided.
- **Decisions need a clear yes in chat.** An answer picked or pre-filled on a
  question card, or a list Claude suggested, is not the user's decision. Read
  lists back in plain words and save them as **suggestions** until the user
  explicitly confirms. Never label anything "owner-supplied" or "agreed"
  without that.
- **One session per project.** Before editing a shared project (OpenSEO,
  the arsenal, a video), check that another Claude session isn't editing it,
  and tell the user if one is.
- **Sound design is a must on every video.** Never leave a big story moment
  (explosion, crash, reveal, impact) silent or "tasteful-quiet" unless the
  user asks for that. Build layered SFX for it and let the key hit punch
  (still ≤ −1 dBTP).
- **The user's sound-effects library (use it first, every video).** Always
  search the Mac for the word **"cinematic"** (file and folder names, including
  iCloud placeholders `.<name>.icloud`; download those with `brctl download`).
  The user has approved these files for use, including the ones downloaded
  from YouTube and the packs with no license note:
  - `~/Desktop/ReelMusic:Sound/`: Trailer Construction (slams, risers, dark
    atmos), PB free cinematic sounds, RS Horror pack, glitch, ambient, explosion
    packs, bass drop, and YouTube SFX videos ("Cinematic Strikes", "10 Free
    Cinematic Whoosh", "15 FREE Cinematic Sound Effects (Opener)", "Free
    Cinematic Sound Effect Pack", transition and swoosh packs).
  - `~/Desktop/AdobePremiere /JPMorgan/SFX/`: **KILLGXXD SFX PREVIEW SOUNDS**
    (IMPACT, DARK HIT, SAVAGE HIT, DOOMED, IT'S TOO LATE, SUB ZERO SWOOSH...),
    **More SFX** (Flash Frame Heavy/Lite, Reverse Wind, Big drum, Glass break,
    Kick Sub), **Swoosh Sounds [Lewi Pilgrim]**.
  - `~/Documents/AEJuice/*/Sound Effects Free`, `~/Music/Music/Media.localized/Music/`
    (Sound Ideas, Premiumbeat.com).
  Claude can't hear: map each file's hits by loudness and tone before placing
  them, align the loudest moment to the picture frame, and never use bells or
  tings on dark trailers.
- **YouTube reference videos:** the user keeps YouTube videos to use as
  style references. Ask for the links (or the folder) at the start of a video
  job and study them with video-eyes before designing.
- **Still-to-motion and GFX, before anything generic:** Flow favorites
  (hearted images in the Flow project's Favorites filter) are the user's shot
  picks; After Effects scripted through `osascript ... DoScriptFile` plus
  `aerender` (full effects: CC Burn Film, Roughen Edges, Turbulent Displace,
  Fractal Noise grain) when the AE MCP panel isn't open; Adobe Fonts through
  the Adobe connector (free with Creative Cloud); Remotion 4.0.5xx with
  `@remotion/effects` (light leak, glow, shine, starburst, zoom blur, chromatic
  aberration, noise displacement, rough edges), `@remotion/three` (3D camera
  moves on stills using Depth Anything depth maps), `@remotion/transitions`
  and `@remotion/motion-blur`.
- **AEJuice library (paid, owned):** `~/Documents/AEJuice` (4.8 GB; PPro, V2,
  FinalCutPro). Ready media to use first for flashes and transitions: Light
  Swipe Transitions (mp4, 4K, screen-blend over the cut), Burning Film and
  Burning Paper overlays, Film Textures (35mm grain), Free Lens Textures, and
  Sound Effects Pro (`1.02/(Footage)`: boom, hit, whoosh_hit, large_whoosh).
  Many files are iCloud placeholders (`.name.icloud`): `brctl download` them.
  The `.mogrt` packs (Seamless, Glitch, Liquid transitions) need Premiere or AE.
- **Camera moves on stills (until real video exists), pick per shot; never a
  plain slow push on every image:**
  snap zoom (crash zoom in 3 to 4 frames, then hold or drift), whip pan
  (horizontal, motion blur, into the next shot), whip tilt (vertical), dolly in
  and dolly out (depth parallax), truck left and right (lateral parallax),
  pedestal up and down, orbit or arc (camera swings around the subject in 3D
  depth), dutch angle (roll 5 to 12 degrees, can roll during the shot),
  push-in with roll, rack focus (blur near or far using the depth map), vertigo
  (dolly zoom: move in while widening), handheld shake (small, breathing),
  impact shake on hits, speed ramp (fast into slow), reveal from black
  (nearest surfaces light first), low angle and high angle (tilt the camera
  under or over the subject), match cut and zoom-through into the next shot.
  Kastor and other hero faces get the dynamic ones: snap zooms, whips, dutch
  rolls, impact shakes.
- The user's Chrome saves downloads to `/Volumes/LACIE SHARE`, not ~/Downloads.
- Goal for both: a modern, slick upgrade layer: GFX, transitions, kinetic and
  word-by-word captions, sound design, a stronger 3-second hook, and
  9:16 / 4:5 / 16:9 versions with thumbnails.
- Re-edits should be ambitious ("make it incredible"): re-cut from the
  full-resolution source clips, not the finished export. New shots, done for
  free: punch-ins and close-ups on source footage (watch resolution), slow
  push-ins, 2.5D parallax on stills (After Effects), and free business-licensed
  stock B-roll (MOX only if historically accurate). High-end transitions
  (whip, zoom-through, match cut, light leak, film burn, glitch), each synced
  with a sound effect. Build it with the arsenal; free AI clips only for shots
  that can't be built or filmed. Never Flow, Higgsfield or TopView unless the
  user asks for one by name.
- Before any full-quality render, show the user a fast **draft of the whole
  piece** (half resolution, draft quality, motion blur off). No partial
  15-second previews unless they ask for one.
- **AI video generation can't run on this iMac** (no NVIDIA GPU). The free
  routes, best first (researched Dec 2026):
  1. **Wan 2.2 on Kaggle**: the default free generator for real, usable clips.
     Wan 2.1/2.2 are Apache 2.0: free, **commercial use allowed, no
     watermark**. A free Kaggle account (phone-verified) gives about 30 GPU
     hours a week on T4 GPUs. Community notebooks run ComfyUI + Wan 2.2 there
     (e.g. estepaoscar/ComfyUI-Kaggle with Wan 2.2 TI2V 5B, kayas881/WanGP-Kaggle).
     Use the 5B model, or 14B as a Q4/Q5 GGUF, to fit the T4. Slow: many
     minutes per 5-second clip. Set it up in a Code tab chat when the user asks.
  2. **Dreamina (CapCut)**: the user has **120 free credits a day** at
     dreamina.capcut.com (video generation). Good for quick daily clips. Check
     watermark and commercial-use terms before using a clip in final work.
  3. **Wan app (create.wan.video)**: free daily check-in credits for the newest
     Wan models (2.5+, closed). Free downloads are **watermarked, 720p**, and
     commercial rights are on paid plans: idea tests only.
  4. **MiniMax H3 (Hailuo 3.0)**: free only as trial credits (hailuoai.video
     new-user credits that expire fast; Krea's small daily credits). Watermarked,
     720p: tests only. **Never self-host H3:** its license reportedly bans local
     use in the US/EU/UK, and it's a 33B model.
  5. Hugging Face free ZeroGPU: about 5 GPU-minutes a day, a tiny test at most.
  Use these only for a shot that can't be built (Remotion, After Effects,
  photos, parallax) or filmed. Never start creation in Flow or Higgsfield;
  nothing paid without the user asking by name.
- **Voices: the user decides per project. Never swap a project's voice
  without asking.**
  - **MOX: keep Lily's voice** (the existing ElevenLabs "Lily" takes in the
    project). Do NOT use the user's cloned voice on MOX. Re-use the existing
    Lily recordings. If a new Lily line is ever needed, it would come from
    ElevenLabs, so ask first (credits, and the free plan doesn't allow
    commercial use).
  - **SHIFT: keep the existing voiceover (Bella/Sarah)** unless the user says
    otherwise.
  - The user's cloned voice is for projects where they ask for "my voice".
- Licence note (tell the user once, then follow their call): the ElevenLabs
  takes may not be cleared for business use if they were made on the free
  plan.
- Sound effects from the user's own library above are approved by the user
  (Dec 6 2026), including YouTube downloads. Music of unknown origin: tell the
  user once, then follow their call.
- The iMac has limited free disk space (about 21 GB). Check before big renders
  and clean up temp files.

## Which tool for which job
| Job | Use |
|---|---|
| Edit, cut, resize, caption, reframe video/audio, transitions, sound mixing; TikTok/Reels/YouTube exports | **ffmpeg-skill** (local, free) |
| Edit raw talking-head footage into a finished video (cut, beat map, look, motion, B-roll, sound, check) | **edit-kit: make-my-video** (six jobs, stops for your OK after each) |
| Ads, promos, product spots (SHIFT) | **motion-kit: premium-commercial-style** first (Lexus-level bar), then build in After Effects or Remotion |
| Explainers, history and story videos (MOX) | **motion-kit: documentary-motion-style** first (the quality bar), then build GFX in **Remotion** or **After Effects**; FFmpeg only for assembly |
| Motion graphics, kinetic text, title cards, logo stings | **Remotion** (motion-kit) or **After Effects** via the AfterEffects connector |
| Upscale for sharp close-ups, slow motion, cut-outs, depth/parallax | **free-ai-kit: local-ai-tools** (Real-ESRGAN, RIFE, rembg, Depth Anything) |
| Fine editing the user wants to do by hand | **Premiere Pro** hand-off files (XML timeline, .srt, separate layers) |
| Voiceover, narration, audiobook, read text aloud, clone voice, transcribe | **my-voice-setup** skill (VoiceStudio, local, free) |
| Photoshop-style edits, background removal, social resizes, PDFs, Adobe Stock, Express designs | **Adobe** connector |
| Landing page / website build | **taste-skill** for a polished company site; **design-kit: landing-page-design** for conversion-focused pages |
| Cinematic landing page from real designs and free background videos | **motionsites-web-builder** (also the MotionSites connector) |
| Hooks, captions, CTAs, TikTok/Reels/Shorts scripts, post ideas | **social-kit** (Vyral skills) |
| Launch plans, positioning, marketing copy, content calendars, outreach | **marketing-team** (Ink, Buzz, Pitch) |
| SEO: keywords, competitors, backlinks, site audits, rankings | **openseo** (free allowance on openseo.so; **ask before** anything beyond it, since extra data is pay-as-you-go) |
| **Watch a video** (review an edit, study a reference like the Vox video, measure pacing/cuts/loudness, find moments) | **video-eyes** (`eyes` CLI, local). Use it to check every draft against its reference before showing the user |
| Website/UI that must not look AI-made | **hallmark** (skip its Together AI step: paid) |
| Explainer illustrations of machines and systems | **anatomy** |
| Instagram (Reels, captions, carousels, plans, DMs) | **instagram-agent** (plus social-kit) |
| YouTube (scripts, titles + thumbnails, retention, Shorts, SEO) | **youtube-agent** (plus social-kit) |
| Polish or critique an existing design | **impeccable** (`/impeccable polish`, `audit`, `critique`) |
| Website or app looks AI-made ("slop") | **unslop** (`/unslop`): audits first, proposes a direction, then fixes spacing, color, icons, copy, type, layout, details, visuals, motion. Free only: never use its paid image generation (fal, Replicate, OpenAI images); Higgsfield is allowed |
| Rebuild or learn from a reference website, app or game ("make one like this") | **craft-anything** (`craft-anything-setup` skill first). Free app, but the build runs Claude Code and uses the user's Claude usage: ask first, use `--rounds 1`. Clean room only; the user's own text, images and brand, never another site's |
| Remove the user's own personal info online (people-search sites, Google), clean up what shows for their name | **footprint-cleanup**: free only, runs in the user's own browser on the Mac with Claude in Chrome, asks before every submission |
| Spy on competitors' ads (book promos, comparable authors) | **paid-ads** `ads-competitor` (AgriciDaniel/claude-ads): reads the public Meta Ad Library and Google Ads Transparency, read-only. Free only: never connect ad accounts, spend money, or use its paid image generation (ads-generate, ads-photoshoot) without the user asking by name |
| Remove AI watermarks or AI labels | **Not added** (user asked Dec 16 2026; declined): guillaumemeyer/watermarks-remover strips SynthID/C2PA AI labels and rewrites text to beat AI detectors. Amazon KDP, YouTube, Instagram and TikTok require AI disclosure. Removing ordinary EXIF or location data from the user's own photos is fine with ffmpeg-skill or exiftool |
| Second opinion, so one AI's mistake or bias doesn't mislead (facts, big decisions, a script's claims, code choices) | **Claude Council** (hex/claude-council, MIT): `/claude-council:ask "question"` asks several other AI models in parallel and Claude compares them. Installed from the author's own marketplace, not the arsenal (its name can't be renamed): `claude plugin marketplace add hex/claude-marketplace` then `claude plugin install claude-council@hex-plugins`. Free seats only: a free Google AI Studio Gemini key and OpenRouter `:free` models, stored with `/plugin configure claude-council`; never a paid key. `--local` uses Claude subagents (costs Claude usage, ask first). The question leaves the Mac to those companies: never send unpublished book text or private info without the user's OK. Keep the heads-up side-check OFF. Agreement between models is not proof: still check facts against real sources. Code tab only (not Cowork) |
| Turn a book or document I own into a skill I can ask questions | **book-to-skill** (`/book-to-skill ~/path/book.pdf`). Then ask `/the-book-name <question>`. Only on files the user owns (their own books, books they bought). **Never set up its "search" mode (libgen-mcp): it pulls pirated books.** On this Intel Mac use the free extractors `pip3 install pypdf ebooklib beautifulsoup4 python-docx`; skip `docling` (too heavy) and `pdftotext` (needs Homebrew). Use only the official virgiliojr94 version, never the fake Leutenegger copy |
| Read or search the web, YouTube transcripts, Reddit, GitHub, RSS | **agent-reach** (official Panniantong/Agent-Reach; program installs per its SETUP.md, from GitHub only, never PyPI). **Read-only:** never log in with the user's cookies and never post or comment: account-ban risk |
| Animation, motion, gestures, UI polish | **emil-design** skills |
| Brand identity, brand voice, slides, design systems, Figma | **design-kit** |
| Find a free API / data source | **dev-kit: public-apis** |
| Drive desktop apps (GIMP, Blender, OBS, LibreOffice...) | **cli-hub** (only if installed) |
| Social posting/scheduling | **Buffer** or **Metricool** connectors |
| Docs, Drive, Gmail-style work | Google Docs / Google Drive connectors |

## Money rule: FREE ONLY
The user is not spending money. Use only free tools and free plans.
- Never use, suggest, or sign up for anything that costs money, uses paid
  credits, or needs a paid plan. If unsure whether something is free, ask
  first; never guess.
- **ElevenLabs**: don't use. Free plan has no cloning and no commercial use.
- **Adobe**: no Adobe Stock licensing, no Firefly/generative features, nothing
  that spends credits. Only features that cost nothing on their account; ask
  first if unsure.
- Stock footage, photos, music: only free sources whose licence allows
  business use (e.g. Pexels, Pixabay, Unsplash). Tell the user the licence.
- Posting: free plans of Buffer or Metricool only.
- Voice: VoiceStudio with MOSS-TTS-Nano (free, commercial OK).

## Adding new tools
The user's tools live in their private GitHub repo
`theguiltyparties/claude-arsenal` (a plugin marketplace). New skills get added
there, then installed in Claude Code (`claude plugin marketplace update arsenal`
and `claude plugin install <name>@arsenal`) and in Cowork (Plugins → Add →
Manage marketplaces → sync, then install).

## The creation stack (use this, in this order; no paid generators)
The arsenal is enough for compelling videos and images, cinematic sound design
and motion graphics. Build with it:
1. **Plan and quality bar:** motion-kit `premium-commercial-style` (ads, SHIFT)
   or `documentary-motion-style` (Vox/MOX). Study references with video-eyes.
2. **Motion graphics and kinetic type:** Remotion (motion-kit + the official
   Remotion skills), HyperFrames + gsap-skills, or After Effects via its
   connector (plus AEJuice packs); motion-skills for explainers, charts and
   lower thirds; lottie-motion-design and emil-design for how motion should
   feel; threejs-skills or Blender MCP for 3D.
3. **Editing real footage:** edit-kit `make-my-video` (cut, beat map, look,
   motion, B-roll, sound, check), ghost-editor for talking-head reels,
   shorts-maker to cut long videos into shorts; ffmpeg-skill for assembly.
4. **Images and stills:** free-ai-kit (Real-ESRGAN upscales, rembg cut-outs,
   Depth Anything 2.5D parallax, RIFE slow motion), Upscayl, Photoshop via the
   Adobe connector, anatomy for explainer illustrations.
5. **Sound design (the most important layer):** **earshot** makes custom SFX
   from words (whooshes, hits, foley, ambience, UI sounds; free, yours to use),
   plus the AEJuice library and free commercial sources (Pixabay, Freesound CC0,
   Sonniss GDC bundles, Openverse audio with a commercial license), edit-kit `video-broll-sound`, the mix targets in
   documentary-motion-style; VoiceStudio for voice.
6. **AI clips only when a shot can't be built or filmed:** Wan 2.2 on Kaggle
   (free, no watermark), Dreamina's free daily credits.

## Video, motion and 3D add-ons (added Dec 9 2026; all free)
Installable plugins (Claude Code / Cowork):
| Plugin | What it's for | Rules |
|---|---|---|
| **hyperframes** (HeyGen) | Write HTML, render MP4: motion graphics, captions, audio-reactive visuals, slideshows; `reverse-any-video` rebuilds a reference video's motion. An alternative to Remotion | **Render locally only.** Never `hyperframes cloud render` (HeyGen billing). Turn its telemetry off (`npx hyperframes telemetry`). Needs Node, FFmpeg, Chrome |
| **gsap-skills** (GreenSock, official) | Correct GSAP animation: timelines, easing, ScrollTrigger. Pairs with HyperFrames and websites | Free |
| **lottie-motion-design** (LottieFiles) | Motion principles: timing, easing, choreography, Disney's 12 principles | Free; reference for any animation |
| **motion-skills** (iart.ai) | Explainers, kinetic typography, animated charts, infographics, lower thirds, talking-head B-roll, Remotion, art direction | Transcripts: local whisper.cpp, **not** its ElevenLabs fallback |
| **shorts-maker** (Claude Shorts) | Long video to vertical shorts: AI picks segments, Remotion animated captions, face tracking | Uses faster-whisper on CPU here (no NVIDIA): slow but works. Free Python packages only |
| **ghost-editor** | Raw talking-head phone take to finished vertical reel: best takes, pause trims, captions, motion scenes, SFX, B-roll; 19 styles | Voices: VoiceStudio, **not** its ElevenLabs route. Its Gemini B-roll/analysis needs a Gemini API key: free tier only, ask first |
| **threejs-skills** | Three.js 3D scenes: lighting, materials, shaders, animation, post-processing | Free; for 3D graphics in Remotion/HyperFrames/web |
| **explainer-video** (Crazy Mei) | 132 code-drawn explainer styles inspired by Vox, Kurzgesagt, Fern, 3Blue1Brown, Johnny Harris; renders 1080p MP4 with captions, Foley and -14 LUFS locally. **First stop for MOX-type documentary explainers** | Free; run `npm install` in its plugin folder first. Use VoiceStudio for narration instead of its online edge-tts |

Tools to know (not plugins; Claude installs on the Mac when needed):
- **Blender MCP** (now the **blender-mcp** plugin, GPL-3): Claude builds 3D scenes in Blender. One-time setup with its `blender-setup` skill: the free Blender app (Intel Mac build), uv, and its add-on. Telemetry is off in the plugin; never tick its consent box. Until Blender is installed, its tools show "can't connect": that's expected.
- **Whisper** (openai/whisper): speech-to-text. Already covered locally (whisper.cpp / faster-whisper in edit-kit, VoiceStudio transcribe).
- **yt-dlp**: now the **video-download** plugin (skill). Downloads video, audio, thumbnails and subtitles; for references and the user's own videos only, never re-uploading others' work.
- **Remotion** and **ffmpeg-skill**: already in the arsenal (motion-kit, ffmpeg-skill).
- **awesome-claude-video-skills** (zhuyansen): a catalog of 180 video repos, security-graded. Use it to find more tools; check license and cost before adding any.
- **MotionClone** (LPengYang, ICLR 2025): AI motion transfer research code. **Needs an NVIDIA GPU: can't run on this iMac**; possible on Kaggle's free GPUs. For copying a reference's motion as graphics, use HyperFrames `reverse-any-video` instead.

- **ponytail was removed from the arsenal (user, Dec 12 2026).** Don't re-add or suggest it.

## Keeping the arsenal installed (rule for whoever edits this repo)
arsenal-guide lists every arsenal plugin as a dependency, so installing or updating
arsenal-guide installs everything. **Whenever a plugin is added to the arsenal, add its name to
`dependencies` in plugins/arsenal-guide/.claude-plugin/plugin.json and bump arsenal-guide's version.**
On the Mac, the arsenal marketplace has auto-update on, so new plugins arrive by themselves.
**Cowork does not install dependencies** (confirmed Dec 2026): there, each plugin is installed by
hand. So whenever a plugin is added, end the reply with an **"Add in Cowork:"** line naming exactly
the new plugin(s) to install (Plugins, then Manage marketplaces, then Sync, then install those).

## Openverse: free openly licensed images and sounds (reference)
Openverse (by WordPress) searches 800M+ openly licensed images and audio. The old openverse-api repo is
archived (moved to WordPress/openverse); nothing to install. Use the free public search at
https://openverse.org or the API (e.g. `https://api.openverse.org/v1/audio/?q=whoosh`, `/v1/images/?q=...`;
anonymous use is rate-limited). **Check every result's license:** CC0 and Public Domain Mark are free for
anything; CC BY and CC BY-SA are fine commercially **with credit** (keep the credit line); **never use NC
(non-commercial) or ND (no-derivatives) items in the user's videos, ads or books.** Save the source URL and
license next to each file used.

## SEO prompt library: Arvow (reference, not installed)
https://arvow.com/prompts: free, public prompts from Arvow (a **paid** SEO blog-writing service). No
license, so open the page and use a prompt; don't copy them into this repo. Read a prompt in full
before using it. **Skip any prompt that needs the Arvow API, Arvow templates or autoblog configs**
(those need a paid Arvow account). Never sign up or buy backlinks. Use with openseo (free allowance)
for data. Useful for the user's sites (portfolio, The Guilty Parties, book pages):
- **SEO Council** (/prompts/seo-council): pressure-test a keyword or page; verdict: write, reshape, skip, fix, rewrite, kill.
- **Technical SEO Audit** (/prompts/technical-seo): crawlability, indexing, headers, redirects, Core Web Vitals, mobile; prioritized fixes.
- **AI Search Intent Extractor** (/prompts/ai-search-intent-extractor): the questions buyers ask ChatGPT/Claude/Perplexity before buying (e.g. book buyers).
- **Money Page Architecture Framework** (/prompts/money-page-architecture-framework): plan the pages that sell (book pages, Buy on Amazon pages).
- **design-dna** (/prompts/design-dna): extract a site's design language and re-skin it onto the user's brand (with Claude in Chrome); pairs with taste-skill, impeccable, unslop.
- Also: 30 Day Claude Code SEO Plan, Backlinks/Content/Technical SEO, Guest Post Opportunity Finder (outreach drafts only, never send without the user's yes).

## Free apps on the Mac (not skills; Claude installs one only when the user asks)
Install by downloading the official Mac file from the project's own site or
GitHub releases page and dragging it to Applications (no Homebrew on this Mac).
The iMac is Intel, macOS Ventura 13.

| App | What it's for | Cost | Works on this iMac? |
|---|---|---|---|
| **Upscayl** (upscayl/upscayl, upscayl.org) | Drag-and-drop AI photo upscaler, Topaz Gigapixel–style. Same engine as Real-ESRGAN in free-ai-kit, but with buttons. Use Upscayl for quick photo upscales; free-ai-kit for video frames and automated jobs | Free (AGPL) | Yes (macOS 12+) |
| **LocalSend** (localsend/localsend) | AirDrop for any device: send files between iPhone, Android, Windows and the Mac on the same Wi-Fi | Free (Apache-2.0) | Yes |
| **AppFlowy** (AppFlowy-IO/AppFlowy) | Free Notion alternative: notes, tasks, project boards; data stays on the Mac | Free (AGPL); paid cloud optional, don't use | Yes |
| **Cap** (CapSoftware/Cap, cap.so) | Screen + camera recorder for polished demo videos with zooms. **The screen recorder to use** | Free for local recording; paid cloud sharing optional, don't use | Yes: use the **Intel** download; needs macOS 13.1+ |
| **Recordly** (webadderallorg/Recordly) | Screen recorder for polished demos (auto zoom, cursor effects) | Free (AGPL) | **No: needs macOS 14 Sonoma.** Don't suggest it until the Mac is upgraded; use Cap |
| OpenScreen (siddharthvaddem/openscreen) | Backup screen recorder if Cap doesn't suit | Free | macOS 13+; Intel support unconfirmed, test first |
| **MoneyPrinterV2** (FujiwaraChoki/MoneyPrinterV2) | Python app that auto-makes YouTube Shorts and auto-posts to YouTube and X through the logged-in browser | Free with local Ollama (slow on Intel); its Gemini image key can cost money, so don't use it | Runs, slowly. **Don't set it up unless the user says yes. Never auto-post to the user's accounts:** mass auto-posting can get the channel or X account flagged as spam |

