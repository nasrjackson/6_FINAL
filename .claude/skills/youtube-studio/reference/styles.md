# Production style recipes

Each recipe gives the order of skills to run and what to watch for. Skill names are written as they appear in Claude Code. Plugin skills may show up with a prefix, for example `hyperframes:hyperframes-registry`.

## A. Talking head with a pro edit
1. Record on a phone: 4K/30, the light in front of you, a lav mic.
2. Run `ghost-editor` for the full pass: transcript cut, b-roll, captions, zooms, sfx. Or use `facecammaxxing` for heavy motion-graphics effects on the face cam: 3D stations, bounce text, blue difference, carousels. These are the free versions of the reel 4 effects.
3. Use `auto-editor` to remove leftover silence and set the pace (`--margin 0.2s`). Use `auto-editor-export` if the user finishes in Premiere, Resolve or FCP.
4. Add `talking-head-b-roll` for line-by-line motion b-roll, and `lower-thirds` for names and sources.
5. Add captions with `subtle` (pick 1 of its 39 styles and keep it the same across the channel) or `remotion-captions`.
6. Run `ffmpeg-skill` for loudness to -14 LUFS and the final export.
7. Use `editing-skills` (behind-the-person, split-screen, orbit-reel, picture-stack and others) for signature moments.

## B. Faceless AI cinematic (free, needs a GPU)
1. Write the script with `yt-script` and narrate it with `local-tts`: Kokoro on CPU, or Chatterbox to clone the user's own voice.
2. Plan the shots with `wan-director`, which writes `shots.json` and runs `wan_shots.py check` and then `render`.
   - Shots are 5 s at 24 fps: 121 frames at 1280×704, or 704×1280 for Shorts.
   - Use "@prev" or `--chain` for continuity.
3. Other engines:
   - `comfy` plugin: `wan-t2v-video` / `wan-flf-video` (first frame to last frame), `ltxv2-video`, `qwen-txt2img` / `z-image-txt2img` for keyframes, `video-upscale` (SeedVR2/RIFE), `video-extend`.
   - Lip-sync talking avatar: the comfy wan-multitalk workflow.
   - No GPU: use the Hugging Face MCP, which has free Spaces with a daily ZeroGPU quota.
4. Do the sound pass: music from ACE-Step (claude-music, see setup.md) and sfx from Mirli/soundbox (optional desktop app).
5. Cut it to the narration with `ghost-editor` or `remotion`, then add captions.
6. **Keep the look consistent:** use the same style tag set and lighting vocabulary on every shot. Train a character LoRA (`train-character-lora`) if one character returns across episodes.

## C. Animated explainer (no GPU needed)
1. Choose the look:
   - `explainer-video` has 132 deterministic styles, for example Vox, Kurzgesagt, Fern and 3Blue1Brown, and renders them in pure code.
   - `animation-skills` offers kurzgesagt, vox, stick-figure, minimalistic-graphics, low-poly, zach-3d-films, dan-koe and others.
   - iart `explainer-video-skills` covers isometric-animation, whiteboard-animation and diagram-animation.
2. Use `hyperframes` for the composition and `hyperframes-registry` for about 450 ready blocks (transitions, titles, charts, 3D).
3. Use `reverse-any-video` (hyperframes) to rebuild a reference video's structure as an editable project. Copy its structure, not its content.
4. Add narration with local-tts, run `beat-sync-editing` on the music, and render.

## D. Motion-graphics heavy
- **Engines:**
  - `remotion` (remotion-best-practices is the router)
  - `hyperframes`
  - `gsap-*`
  - `remocn` (shadcn-style Remotion components)
  - `bang-motion` (intros, bumpers, lower thirds, kinetic type in the browser)
  - `motion-graphics-studio`
  - `motion-reel`
- **Type:** `kinetic-typography`, `caption-animation`, `text-message-video`.
- **Brand pieces:** `logo-animation`, `youtube-intro-outro`, `motion-background`, `color-motion`.
- Learn `animation-principles` and `motion-art-direction` first, so the motion has weight and easing rather than a template look.

## E. Math and diagrams
- `manim-skill` for 3Blue1Brown-style animation: equations, graphs, geometry.
- `diagram-animation` and `whiteboard-animation` for processes and systems.

## F. 3D
- `blender-agent-skills` has 28 skills. Run them headless: `blender -b -P script.py`. Start with blender-core, then:
  - blender-scene-setup
  - blender-camera-framing
  - blender-animation
  - blender-rendering
  - blender-compositing
- `webgl-animation-skills` (Three.js and shaders) for 3D rendered in the browser.

## G. Data story
- `chart-animation`, `animated-infographic`, `presentation-video`, `map-animation` (Vox-style maps).
- `animation-skills`: map-route, graph and breakdown.
- Always cite the data source on screen and in the description.

## H. Shorts and Reels
- `claude-shorts`: turns a long video into ranked clips, tracks the face, adds Remotion captions and exports for each platform.
- `yt-shorts` and `short-form-video` for scripting; `countdown-video` and `ranking-list` (editing-skills) for list formats.
- Reuse the long video's best 20–45 s moments. The hook must work with the sound off.

## Channel identity (make it look different)
Build these once and keep them in `channel/`:
- a palette of 2–3 colours and a font pair (one Arabic, one Latin);
- an intro of at most 3 s, or no intro at all;
- a lower-third style, a caption style, a transition family, and an sfx kit.

Build them with:
- `logo-animation`
- `youtube-intro-outro`
- `brand-setup` (if the YouTube editor repo is cloned)
- `theme-factory` and `canvas-design` from the Anthropic example-skills

Then reuse them in every video. Consistency is what makes a channel recognisable.
