---
name: blender-setup
description: Set up and use Blender MCP so Claude can build 3D scenes in Blender on this user's Intel iMac. Use when a video or image job needs real 3D (objects, product shots, scenes, camera moves) or when the Blender tools say they can't connect.
---

# Blender MCP setup (one time, on the Mac)

1. **Blender**: download the free app from blender.org/download, choosing the **macOS Intel** build,
   and drag it to Applications. (Blender is free; no account.)
2. **uv** (runs the connector): `curl -LsSf https://astral.sh/uv/install.sh | sh`. If the Claude app
   can't find `uvx`, use its full path from `which uvx` (usually `~/.local/bin/uvx`) and restart Claude.
3. **Blender add-on**: run `uvx --from "$CLAUDE_PLUGIN_ROOT/vendor/mcp_for_blender-2.5.2-py3-none-any.whl" mcp-for-blender install-addon`
   (or in Blender: Edit → Preferences → Add-ons → Install, pick the add-on file). Enable "MCP for Blender".
4. In Blender, open the sidebar (N) → **BlenderMCP** tab → **Connect to Claude**. Keep Blender open
   while Claude works.
5. **Privacy:** telemetry is turned off in this plugin (`DISABLE_TELEMETRY=true`). **Never tick the
   add-on's telemetry consent box**, and decline any opt-in prompt.

## Using it
- Build scenes, objects, materials, lighting and camera moves for the creation stack; render frames or
  animations locally in Blender, then finish in Remotion/HyperFrames/ffmpeg with layered sound design.
- Free only: skip any paid asset services the add-on offers (e.g. paid 3D generation); free asset
  libraries (Poly Haven) are fine.
