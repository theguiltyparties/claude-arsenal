# Arsenal

My curated Claude skills, packaged as one plugin marketplace so the same set
works in **Claude Code** and **Cowork**.

## Plugins

### `arsenal-guide` (install this everywhere)
Two skills: **my-toolkit** (which tool to use for which job, so Claude picks
the right one if you forget) and **my-voice-setup** (how VoiceStudio runs in
Docker on the iMac and which voice engine is allowed for books you sell).

### `motion-kit`
**premium-commercial-style** (Lexus-level ads plus what wins on TikTok:
hook, product grammar, light sweeps, grade, minimal type, ASMR sound, QA),
**documentary-motion-style** (the Vox/MOX quality bar and build method:
style bible from references, storyboard, Remotion/After Effects graphics,
typography, parallax, texture, transitions with sound, mix targets, QA
checklist), plus **remotion-video-creation**, **video-editing** and
**motion-advanced** from affaan-m/ecc (MIT). Remotion is free for individuals
and companies up to 3 people. Needs Node.js.

### `free-ai-kit`
**local-ai-tools**: Real-ESRGAN (BSD-3) upscaling, RIFE v4.6 (MIT) slow motion,
rembg (MIT) cut-outs and Depth Anything V2 Small (Apache-2.0) depth maps, with
a one-time `setup.sh` (checksums verified) and tested `cutout.py` / `depth.py`
helpers. Installs into `~/ClaudeWork/.ai-tools`. About 1.5 GB.

### `edit-kit`
**make-my-video** runs six small jobs in order and stops for your OK after
each: **video-cut** (sync check, word-level transcript with faster-whisper,
retakes and pauses removed with FFmpeg, re-recorded lines swapped in),
**video-beat-map** (graphics only on numbers, lists and things you can
picture), **video-look** (a design system from 2–4 screenshots you love),
**video-motion** (storyboard stills first, then one graphic, then the rest in
Remotion), **video-broll-sound** (free B-roll, effects, voice cleanup, ducked
music, -14 LUFS) and **video-check** (Claude watches the render with `eyes`
and turns every note into a rule in `~/ClaudeWork/video-system/LESSONS.md`).
Based on Duncan Rogoff's six-job method, rebuilt with free tools only.
Needs FFmpeg, Python 3.10+, Node.js and `eyes`; faster-whisper installs into
`~/ClaudeWork/.ai-tools/whisper-venv`.

### `design-kit`
| Skill | Source | What it does |
|---|---|---|
| landing-page-design | elayadesign/ai-design-skills | Landing page from scratch: intake, structure, copy, visual system |
| figma-designer | elayadesign/ai-design-skills | Structured Figma work: variables, text styles, auto layout, components |
| frontend-design-direction | affaan-m/ecc | Stronger, product-specific design judgment for any web UI |
| design-system | affaan-m/ecc | Extract/audit design tokens from a codebase, with HTML preview |
| frontend-slides | affaan-m/ecc | Animated HTML presentations, PPTX → web, PDF export |
| brand-discovery | affaan-m/ecc | Multi-session brand identity interview |
| brand-voice | affaan-m/ecc | Writing-style profile built from real copy |
| motion-foundations | affaan-m/ecc | Motion tokens and springs for React / Next.js |
| motion-patterns | affaan-m/ecc | Ready-made animation patterns (modals, toasts, page transitions…) |
| frontend-a11y | affaan-m/ecc | Accessibility patterns for React / Next.js |

### `voice-kit`
| Skill | Source | What it does |
|---|---|---|
| voicestudio | debpalash/VoiceStudio | TTS, voice design, transcription, dubbing via the local VoiceStudio app |

**voice-kit only works on a computer where the VoiceStudio app is installed and
running** (it talks to `http://localhost:3900`). Install it from
https://github.com/debpalash/VoiceStudio/releases/latest.

### `ffmpeg-skill`
Local video/audio editing with FFmpeg (cut, join, reframe, captions, silence
removal, loudness, YouTube/TikTok exports). Copied from the author's published plugin
(kajisho5/ffmpeg-skill, `plugin` branch at 3db1b2f, MIT, v4.7.0). Copied
rather than linked because linking needs a newer `git` than some Macs have.
To update it, ask Claude to re-copy the latest `plugin` branch.
**Needs FFmpeg 6.1+ and Python 3.10+ on the same computer**
(macOS: `brew install ffmpeg`).

### `cli-hub`
One skill that lets Claude drive desktop apps through CLI-Anything's tools.
When a task needs an app (GIMP, Blender, OBS, Inkscape, Audacity,
LibreOffice, Kdenlive, Krita, draw.io, Zotero and ~60 more), it installs just
that app's CLI with `cli-hub install <name>` instead of loading all 70 app
skills into every session. Copied from HKUDS/CLI-Anything (Apache-2.0).
**Needs Python 3 + pip, and the real app installed, on the same computer.**

### `cli-anything`
The official CLI-Anything plugin (copied from HKUDS/CLI-Anything at 34f5195).
Adds `/cli-anything` commands to build, test and refine a new CLI for an app
that isn't in the hub yet. Only needed if you want to make new ones.

### `dev-kit`
| Skill | Source | What it does |
|---|---|---|
| public-apis | public-apis/public-apis | Search ~2,400 free APIs by keyword, category, key/no key, HTTPS, CORS |

The catalog is bundled (snapshot of commit 4c134b6); the skill can refresh it
from the live list. Needs Python 3.

### `impeccable`
From impeccable.style (pbakaus/impeccable, Apache-2.0, v4.10.0). One skill
with 24 commands such as `/impeccable polish`, `/impeccable audit` and
`/impeccable critique`, plus anti-pattern detection. Its hooks run a small
checker at session start and after file edits (it downloads its engine from
the author's GitHub releases, checksum-verified, the first time). Arsenal
change (4.10.1): the hooks' Windows-only fields were removed and the `env`
setting inlined into the command, so Cowork's sync shows no warnings.

### `taste-skill`
From tasteskill.dev (Leonxlnx/taste-skill, MIT, v2.5.1). Builds professional
company websites at a high design bar and checks them in a real browser.
Needs Node.js.

### `emil-design`
From emilkowalski/skill (MIT). 20 skills: animate, choreograph, gestures,
improve/review/remove animations, animation performance, apple-design,
break-ui, prototype, pick-ui-library, mobile-native, Sonner, Swift, Expo and
more.

### `motionsites-web-builder`
From Motionsites-AI/claude-skill. Builds cinematic landing pages from real
MotionSites designs and free background videos, then screenshots and fixes the
result (needs Python + Playwright for the screenshot step). Skill code MIT; the
example prompts and media are © MotionSites, usable for building sites
(including for clients) but not for resale as a collection.

### `social-kit`
From vyralcontent/content-skills (MIT). 7 skills: viral-hooks,
viral-captions-and-ctas, viral-tiktok-content, viral-instagram-reels,
viral-youtube-shorts, viral-short-form, viral-short-form-ideas.

### `marketing-team`
From tonone-ai (via tons-of-skills-marketplace, MIT). Agents Ink, Buzz and Pitch
plus 12 skills: launches, positioning, messaging, copy, landing pages, content
briefs and clusters, distribution, outreach.

### `openseo`
From every-app/open-seo (MIT). 9 SEO skills plus the OpenSEO MCP
(app.openseo.so/mcp): keyword research, competitors, backlinks, site audits,
rank tracking, AI visibility. Free to try with an openseo.so account; SEO data
beyond the free allowance is pay-as-you-go (DataForSEO), so Claude asks first.

### `video-eyes`
Claude Eyes (moritzkremb/claude-eyes, MIT): lets Claude watch videos locally:
index, contact sheets, transcript and on-screen text search, zoom, and
"editing DNA" (cuts per minute, shot lengths, captions, loudness, palette) to
copy a reference or check an edit. Needs its free CLI: `uv tool install
git+https://github.com/moritzkremb/claude-eyes` (or pipx), then `eyes setup --fix`.

### `hallmark`
Nutlope/hallmark (MIT): anti-AI-slop design skill. The optional Together AI
comp step needs a paid API key, so it's skipped under the free-only rule.

### `anatomy`
wheresryan22/anatomy (MIT): interactive isometric SVG illustrations of real
machines and systems. Needs Node.js 20.10+ and Chrome.

### `instagram-agent` and `youtube-agent`
Jakeschincariol (MIT): 13 Instagram skills and 11 YouTube skills (hooks,
captions, scripts, titles and thumbnails, retention, Shorts, plans, audits).

### `ponytail`
DietrichGebert/ponytail (MIT): simplest-code mode for coding projects. Its
hooks log a row per turn to `~/.config/ponytail`. Install only if you code.

### `task-observer`
"One Skill to Rule Them All" by Eoghan Henn / [rebelytics.com](https://rebelytics.com)
(copied from jonbobo212/task-observer; canonical source
github.com/rebelytics/one-skill-to-rule-them-all), CC BY 4.0. Watches work
sessions, logs corrections and preferences to
`~/ClaudeWork/skill-observations/log.md`, and proposes skill improvements.
Share that log to have the arsenal updated.

## Install

### Claude Code (terminal / desktop / IDE)
```
/plugin marketplace add theguiltyparties/claude-arsenal
/plugin install arsenal-guide@arsenal
/plugin install motion-kit@arsenal
/plugin install free-ai-kit@arsenal
/plugin install task-observer@arsenal
/plugin install design-kit@arsenal
/plugin install voice-kit@arsenal
/plugin install ffmpeg-skill@arsenal
/plugin install cli-hub@arsenal
/plugin install cli-anything@arsenal
/plugin install dev-kit@arsenal
/plugin install motionsites-web-builder@arsenal
/plugin install social-kit@arsenal
/plugin install marketing-team@arsenal
/plugin install openseo@arsenal
/plugin install video-eyes@arsenal
/plugin install hallmark@arsenal
/plugin install anatomy@arsenal
/plugin install instagram-agent@arsenal
/plugin install youtube-agent@arsenal
/plugin install impeccable@arsenal
/plugin install taste-skill@arsenal
/plugin install emil-design@arsenal
```

### Cowork (Claude desktop app)
Add a plugin marketplace from GitHub in the app's plugin settings, enter
`theguiltyparties/claude-arsenal`, then install the plugins you want.

The repo is private, so the computer needs to be signed in to GitHub
(e.g. `gh auth login`) for the marketplace to load.

### Getting updates
After this repo changes: `/plugin marketplace update arsenal` in Claude Code
(Cowork refreshes from its plugin settings).

## Adding more

Two ways:

- **Copy** a plain skill (just a folder with `SKILL.md` and maybe some
  reference files) into a kit, as below. You control the version.
- **Point at** a repo that already publishes its own Claude plugin (it has a
  `.claude-plugin/` folder): add an entry to `.claude-plugin/marketplace.json`
  with a `github` source. Updates come from the author. Avoid `git-subdir`
  sources: they need a newer `git` (sparse-checkout) than older Macs have.

To copy a skill:

1. Copy the skill folder (the one containing `SKILL.md`) into
   `plugins/<kit>/skills/`, or make a new kit under `plugins/` with its own
   `.claude-plugin/plugin.json` and add it to `.claude-plugin/marketplace.json`.
2. Copy the source repo's LICENSE into `licenses/`.
3. Bump the `version` in the kit's `plugin.json` and in `marketplace.json`.
4. Commit and push, then update the marketplace in Claude Code / Cowork.

Keep kits small: each installed skill adds to what Claude has to choose from in
every session. Install a kit only where you use it.

## Sources and licenses

Skills are copied unchanged from these upstream repos:

| Upstream | Commit | License |
|---|---|---|
| elayadesign/ai-design-skills | 456d9e0 | MIT |
| affaan-m/ecc | 4adeee6 | MIT |
| debpalash/VoiceStudio (skills/voicestudio only) | e9a8bc2 | AGPL-3.0 |
| kajisho5/ffmpeg-skill (published plugin, copied) | 3db1b2f | MIT |
| public-apis/public-apis (converted to a searchable catalog) | 4c134b6 | MIT |
| pbakaus/impeccable (plugin folder) | b49177d | Apache-2.0 |
| Leonxlnx/taste-skill | 6c0b5c7 | MIT |
| emilkowalski/skill | 64eb3de | MIT |
| Real-ESRGAN ncnn-vulkan macOS 20220424 (downloaded by setup.sh) | v0.2.5.0 | BSD-3 |
| rife-ncnn-vulkan macOS (downloaded by setup.sh) | 20221029 | MIT |
| rembg (pip) / Depth Anything V2 Small ONNX (downloaded) | 2.0.88+ / onnx-community | MIT / Apache-2.0 |
| Motionsites-AI/claude-skill | 2.0.0 | MIT (code) / © MotionSites (examples, media) |
| vyralcontent/content-skills | 349e495 | MIT |
| tonone-ai marketing-team (tons-of-skills-marketplace) | 1.9.1 | MIT |
| every-app/open-seo (plugins/openseo) | 6f68494 | MIT |
| moritzkremb/claude-eyes (skill) | a540961 | MIT |
| Nutlope/hallmark (skills/hallmark) | 04977e1 | MIT |
| wheresryan22/anatomy | 1482e84 | MIT |
| Jakeschincariol/instagram-agent-skill | d03c56b | MIT |
| Jakeschincariol/youtube-agent-skill | a2feb21 | MIT |
| DietrichGebert/ponytail | ebd8654 | MIT |
| Task Observer (jonbobo212/task-observer; rebelytics) | 281f134 | CC BY 4.0 (credit Eoghan Henn) |
| HKUDS/CLI-Anything (cli-hub-meta-skill and plugin copied) | 34f5195 | Apache-2.0 |

Full license texts are in `licenses/`.
