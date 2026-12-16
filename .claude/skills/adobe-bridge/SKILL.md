---
name: adobe-bridge
description: Drives the user's own Adobe After Effects and Photoshop on macOS with Adobe's built-in ExtendScript - build comps, keyframes and expressions, render with aerender, and fill Photoshop thumbnail templates to export A/B variants. Use for "do it in After Effects", "make the motion in AE", "render the comp", "make 3 thumbnails from my PSD", or any task that should end inside AE or Photoshop rather than code-rendered video.
---

# Adobe bridge (After Effects + Photoshop, macOS)

You write ExtendScript (`.jsx`), then run it inside the app the user already owns. Only Adobe's own scripting is used, through AppleScript. There are no third-party plugins and nothing goes over the network.

## One-time setup (the user does this, once)
1. **After Effects scripting:**
   - In After Effects, open Settings (Preferences) → **Scripting & Expressions**.
   - Turn on **Allow Scripts to Write Files and Access Network**. The bridge needs it to hand results back.
2. **Arabic text:**
   - Preferences → **Type** → Text Engine: **South Asian and Middle Eastern**, then restart After Effects.
   - Without this, Arabic letters show disconnected.
3. **macOS permission:** the first run pops up "Terminal wants to control Adobe After Effects/Photoshop". Click **OK**.
   - If it was denied: System Settings → Privacy & Security → **Automation** → Terminal → tick the Adobe apps.
4. **Fonts:** Cairo, Tajawal, IBM Plex Sans Arabic, Almarai and Noto Kufi Arabic come from `youtube-studio/scripts/setup_mac.sh`. Use their PostScript names, for example `Cairo-Bold`.

## Run a script
```bash
S=.claude/skills/adobe-bridge
bash $S/scripts/adobe_run.sh ae my_script.jsx '{"title":"..."}'   # After Effects
bash $S/scripts/adobe_run.sh ps my_script.jsx '{"template":"..."}' # Photoshop
bash $S/scripts/ae_render.sh project.aep "Comp Name" renders/out.mov
```
- The JSON becomes a global `ARGS`. The script's **last expression** is printed. Errors print as `ERROR: … (line n)` and exit 1.
- The app must be open, with no modal dialog showing.
- Write the `.jsx` file in UTF-8. The wrapper reads it as UTF-8, so Arabic string literals are fine.

## Examples
- `examples/ae_title_card.jsx`: a comp with a background, a centred title, eased position and opacity, and a spring expression on scale.
- `examples/ps_thumbnail_variants.jsx`: opens a PSD template, swaps the `TITLE` text layer for each title, and saves `thumb_1..n.jpg`. Use it for YouTube's 3-way test.

## Working rules
- **Undo groups:** wrap changes in `app.beginUndoGroup(...)` / `app.endUndoGroup()` so the user can undo them in one step.
- **Don't save over files:** never save over the user's `.aep` or `.psd`. Save as a new file in the video folder (`videos/<date>-<slug>/`).
- **Long renders:** render with `ae_render.sh` (aerender). It runs headless and doesn't block the UI. In the scripting API, use `app.project.renderQueue` only for quick tests.
- **When to use which:** keep the channel's motion kit in Remotion/HyperFrames, where it can be versioned and reused. Use After Effects for one-off hero shots, existing AE templates, or when the user wants to tweak by hand afterwards.
- **Check the result:** read the printed result, then look at a frame. Run `ffmpeg -ss 1 -i out.mov -frames:v 1 check.png` and view it.
- **Premiere:** it has no AppleScript entry point here. Hand off with `auto-editor-export` (XML) or FCPXML instead.
