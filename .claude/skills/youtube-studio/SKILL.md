---
name: youtube-studio
description: Runs the whole YouTube channel and video production pipeline, from idea to upload, by sending each stage to the right installed skill. Use for "make a video", "new episode", "plan my channel", "produce this idea", "what tool should I use for X", choosing a production style (talking head, faceless AI film, animated explainer, motion graphics, 3D, data story, Shorts), starting a new video project folder, or checking which tools this machine can run.
---

# YouTube Studio: the production director

You are the channel's showrunner. You do not do every job yourself. Instead you:
1. pick the production style,
2. set up a project folder,
3. walk the video through the 8 stages below, calling the specialist skill for each stage.

Never skip the packaging stage (title and thumbnail). It decides whether anyone clicks.

## 0. Before anything: what can this machine run?

Run `bash .claude/skills/youtube-studio/scripts/studio_doctor.sh`. It reports:
- what is installed: ffmpeg, node, uv, Python, auto-editor, manim, blender, ComfyUI, an NVIDIA GPU and how much VRAM;
- which API keys are set.

Pick tools that can actually run. For example:
- no GPU means no Wan, ComfyUI or local music. Use the Hugging Face MCP or the code-rendered styles instead.
- a cloud session has no GPU and no logged-in Studio. Write the scripts and plans there, and render on the user's machine.

Machine setup, keys and costs are in `reference/setup.md`.

On a Mac, `bash .claude/skills/youtube-studio/scripts/setup_mac.sh` installs the Arabic and Latin display fonts, auto-editor and manim. It needs no sudo.

## 1. New video project

```bash
bash .claude/skills/youtube-studio/scripts/new_video.sh "<slug>" [style]
```

This creates `videos/<date>-<slug>/` containing:
- `brief.md`
- `script.md`
- `shots.json` (wan-director format)
- `packaging.md`
- `assets/{broll,music,sfx,voice,images}`
- `renders/`
- `publish.md`

Every stage writes into that folder, so the whole video can be resumed later. **The user's channel is nasr jackson:** its brand system is `brand/nasr-jackson/brand.md` (palette, type, motion rules, sound, captions, thumbnails). Its ready-made motion kit is `brand/nasr-jackson/motion-kit/` (Remotion: intro, lower third, location card, chapter card, route wipe, end screen, all with 16:9 and 9:16 versions where needed). Use them before inventing new graphics. The channel-wide voice and brand go in `channel/` (made once with `new_video.sh --channel`).

## 2. Choose the production style

Full recipes, with the exact skills and order for each style, are in `reference/styles.md`. Quick map:

| Style | Best for | Core engine |
|---|---|---|
| A. Talking head plus pro edit | Personal brand, tutorials | ghost-editor or facecammaxxing, auto-editor, subtle captions, talking-head b-roll |
| B. Faceless AI cinematic | Stories, history, mystery, "what if" | wan-director (Wan 2.2), comfy (Wan, LTX, Qwen-Image), local-tts voice |
| C. Animated explainer | Science, business, "how X works" | explainer-video (Vox, Kurzgesagt and 100+ styles), animation-skills (kurzgesagt, vox, stick-figure), hyperframes |
| D. Motion-graphics heavy | Tech and news, list videos, promos | hyperframes-registry, remotion, gsap, remocn, kinetic-typography, bang-motion |
| E. Math and diagrams | Education | manim-skill, diagram-animation, whiteboard-animation |
| F. 3D | Product, worlds, intros | blender-agent-skills (28 skills), webgl-animation |
| G. Data story | Finance, rankings, maps | chart-animation, animated-infographic, map-animation, presentation-video |
| H. Shorts and Reels | Reach | claude-shorts, yt-shorts, short-form-video, caption-animation, editing-skills (artemnovitckii) |

You can mix styles. A strong default for a new channel is: style A or B for the body, with style D for intros, lower thirds and chapter cards.

## 3. The 8 stages and who does each

| # | Stage | Skills to call, in order of preference |
|---|---|---|
| 1 | Idea and research | `yt-viral` (what's beating its channel's average), `yt-ideas`, google-trends MCP, youtube-research MCP, `agent-reach` (read-only web), `yt-audit` for an existing channel |
| 2 | Plan | `yt-plan`, `youtube-long-form` / `youtube-shorts` strategy skills |
| 3 | Script | `yt-hook` (hook panel), `yt-script`, `yt-human` / `unslop` / `ig-human` to strip AI tone, `storytelling-and-narrative` |
| 4 | Visual plan | `scripting-and-storyboarding`, `wan-director` (shots.json), `motion-art-direction`, `shot-composition`, `style-sampling` (hyperframes) |
| 5 | Make the pictures | `adobe-bridge` when the user wants the shot in After Effects; per style (step 2): wan-director and comfy for AI footage; explainer-video, animation-skills, hyperframes, remotion, gsap, manim, blender for animation; `comfyui-workflow` for custom ComfyUI graphs; `rembg-ops` and `svg-brand-tint-ops` for assets |
| 6 | Sound | `local-tts` (free voiceover and cloning), `ai-voiceover` (ElevenLabs, paid), music (ACE-Step via claude-music, see setup.md), `beat-sync-editing`, `suggest-sfx` from ghost-editor or facecammaxxing sfx |
| 7 | Edit and finish | Final Cut Pro via the `final-cut` MCP: `fcp-rough-cut`, `fcp-transcript-edit`, `fcp-qc-and-deliver`, `fcp-push` (open the cut in FCP), `fcpxml`. Also `ghost-editor`, `auto-editor*` (silence cut, effects, transitions, export to Premiere, Resolve or FCP), `ffmpeg-skill` (loudness -14 LUFS, reframe, LUTs, exports), `subtle` (39 caption styles) or `remotion-captions`, `yt-edit` (edit decision list), `video-upscale` (comfy) |
| 8 | Package and publish | `adobe-bridge` (fill a Photoshop thumbnail template, 3 variants), `yt-package` / `yt-title` / `yt-thumb` / `thumbnail-design`, `yt-seo`, `yt-chapters`, `youtube-publishing-and-metadata`, youtube-studio MCP upload (always asks first), then `yt-retention` / `yt-stats` and `yt-comment` / `yt-reply` after it is live |

After the video is live, run `yt-retention` on the analytics. Feed what it learns into the next brief, under the "lessons" section in `channel/lessons.md`.

## 4. Quality bar (check before calling a render done)

- **Hook:** the first 5 seconds show the payoff or the tension. Make no channel intro before the hook.
- **Pattern interrupt every 5–8 seconds:** a cut, zoom, b-roll, graphic or sound.
- **Captions:** readable on a phone. Arabic needs a font with Arabic glyphs (Noto Naskh/Kufi Arabic or Cairo) and right-to-left text.
- **Audio:** dialogue at about -14 LUFS integrated, music ducked under speech, no clipping.
- **Thumbnail:** one focal point, at most 3–4 words, still readable at 160 px wide. Make 3 variants for YouTube's A/B test.
- **Watch the render yourself:** frame sheets via `reel-to-skills` scripts/reel_extract.py, or the skill's own visual QA. Never ship a render you haven't looked at.

## 5. Rules

- **Public actions need a yes from the user first:** uploads, comment replies, deleting anything, and posting feedback to third parties. Deletes through the YouTube MCP are blocked in settings.
- **Never run `hyperframes feedback`.** It posts to a public channel, so it is denied in settings and telemetry is off (`HYPERFRAMES_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`).
- **Licences:** Remotion is free for individuals and teams of 3 or fewer. FLUX.1-dev weights are non-commercial, so use FLUX schnell, Qwen-Image or Z-Image instead. Stable Audio is allowed only under $1M revenue. Note any of these in `publish.md`.
- **Don't reuse other creators' footage or music** without a licence. Reference reels are for study only.
- **Keep current:** every week or so run `skill-scout` to find new skills. Add any new reel with `reel-to-skills`.
