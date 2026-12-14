---
name: craft-anything-setup
description: Install and use Craft Anything (ArtCraft's free open-source app) on this user's Intel iMac to study a website, app or game and have Claude Code build the user's own version. Use when the user wants to rebuild, recreate or learn from a reference site or app, or asks about Craft Anything.
---

# Craft Anything on this Mac

Craft Anything (https://github.com/storytold/craft-anything, MIT or Apache-2.0, early alpha) studies
a target (website, app or game), has a coding agent build a new project, compares it with the
original and refines it. It runs on macOS 11 and later, so the Intel iMac on Ventura 13 is fine.
Showing another app's window needs macOS 14, so on this Mac work from websites and pictures.

## Install (once, only with the user's OK)

1. Download `craft-anything-<ver>-macos-universal.dmg` from
   https://github.com/storytold/craft-anything/releases/latest (universal works on Intel; it is
   signed and notarized). Drag the app into /Applications.
2. Link the command-line tool that ships inside the app:
   ```sh
   mkdir -p ~/.local/bin
   ln -sf "/Applications/Craft Anything.app/Contents/MacOS/craft-anything-cli" ~/.local/bin/craft-anything-cli
   ~/.local/bin/craft-anything-cli --version
   ```
3. Connect it to Claude: run `~/.local/bin/craft-anything-cli setup --dry-run`, show the user the
   plan, and apply it only after their yes. Then restart the Claude app. The `craft-anything` skill
   in this plugin covers the tools once they are connected.

## Rules for this user

- **It uses the user's Claude usage.** Building runs the user's own Claude Code in the background:
  a first build plus up to 6 refinement rounds in the app (2 in the CLI). The user watches usage
  closely. Before any rebuild, say it will use their Claude plan usage and get a yes. Prefer the
  CLI with `--rounds 1` or 2 and stop after the first good result.
- **Clean room stays on** (the default): it works only from what a visitor can see. Don't switch
  on Deep mode unless the user asks.
- **Make the user's own version, not a copy.** Use references for layout, motion and structure;
  put in the user's own text, images, brand and colours. Never reuse another site's logo, copy,
  photos or trademarks.
- For the user's two websites, the website rules in `my-toolkit` still apply after a rebuild
  (taste-skill, impeccable and unslop audits; every screen size and zoom).
- Free only: the app is free. Don't sign up for anything paid in it.

## Quick use

- App: open Craft Anything, pick Website, App or Game, describe what you want, press Start.
- CLI: `craft-anything-cli rebuild https://example.com "Recreate this layout with my content" --rounds 1`
