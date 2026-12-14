---
name: video-download
description: Download a video, its audio, thumbnail or subtitles/transcript from YouTube, Instagram, TikTok, X, Vimeo and 1,000+ other sites with yt-dlp. Use when the user pastes a video link and wants it saved, wants a reference clip to study, wants the audio or captions, or wants their own uploaded videos back.
---

# Download video with yt-dlp

yt-dlp (github.com/yt-dlp/yt-dlp, public domain) is a free command-line downloader. It runs on the Mac.

## Install (once, on the Mac; no Homebrew)
`uv tool install yt-dlp` (install uv first if missing: `curl -LsSf https://astral.sh/uv/install.sh | sh`).
FFmpeg is needed to merge video+audio (the ffmpeg-skill plugin covers it). Update with `uv tool upgrade yt-dlp`
when a site stops working (sites change often).

## Common commands (save into the current project folder)
- Best quality MP4: `yt-dlp -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" -o "%(title)s.%(ext)s" URL`
- Audio only (MP3): `yt-dlp -x --audio-format mp3 URL`
- Subtitles/auto-captions only: `yt-dlp --write-subs --write-auto-subs --sub-langs en --skip-download URL`
- Thumbnail only: `yt-dlp --write-thumbnail --skip-download URL`
- Just one section: `yt-dlp --download-sections "*1:20-1:45" URL`
To study a reference video (pacing, cuts, sound), prefer **video-eyes** (`eyes index URL`): it downloads
and analyzes in one step.

## Rules
- Use downloads for **reference and study**, or for **the user's own videos**. Never re-upload, repost
  or put someone else's footage, music or voice into the user's videos without permission or a license.
- No cookies or logins from the user's browser, and never download private or paid content.
- Keep the source URL with each saved file.
