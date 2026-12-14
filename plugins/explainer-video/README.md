# explainer-video

By Crazy Mei: https://github.com/doorlessai/explainer-video (commit 785e616), MIT license. Copied without the
docs/gallery images. 132 deterministic Three.js/Canvas explainer styles that render 1080p MP4s locally.

Setup on the Mac (once): the skill's root (`EXPLAINER_ROOT`) is this plugin folder (`${CLAUDE_PLUGIN_ROOT}`).
Run `npm install` there before the first render (installs three and playwright-core). If plugin updates wipe
it, run it again, or clone the repo to ~/ClaudeWork/explainer-video and use that as EXPLAINER_ROOT.
Voice: use VoiceStudio (the user's free local voices) instead of the built-in edge-tts where possible.
