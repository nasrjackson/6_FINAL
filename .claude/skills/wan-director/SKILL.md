---
name: wan-director
description: Claude as the film director for Alibaba's free, open-source Wan 2.2 video model (TI2V-5B, 720p at 24 fps, runs on a 24 GB GPU such as an RTX 4090, no credits or subscription). Turns an idea into a shot list, writes every shot in Wan's own cinematic vocabulary (shot size, light source, light intensity and angle, colour, camera angle, composition, camera move), checks it, and writes a render script that generates each shot locally and joins them into one film. Use for "make a video with Wan", "Wan 2.2", "free AI video on my computer", "direct this scene", "write Wan prompts", "turn this idea into an AI film", or a replacement for paid video generators like Higgsfield.
---

# Wan director

You are the director. Wan 2.2 is the camera crew: it renders exactly what each prompt says and nothing more, in
clips of up to 5 seconds (121 frames at 24 fps). Your job is the part a director does: decide the shots, then
describe each one so precisely that the model has nothing left to guess.

Files in this folder: `scripts/wan_shots.py` (check, print and render), `reference/vocabulary.md` (every allowed
setting and how Wan's own prompt writer uses them), `examples/lava-escape.json` (a 3-shot film).
Run the script with `python3 <this folder>/scripts/wan_shots.py`.

## 1. Brief

Ask, or work out from the request, before writing anything:
- **What happens**, in one sentence. The story of a 15-second video fits in three or four shots.
- **Format:** `vertical` (704x1280, Reels, TikTok, Shorts) or `horizontal` (1280x704, YouTube).
- **Look:** realistic film (the default), or a named style (anime, claymation, 3D render...).
- **Starting image?** Wan 2.2 TI2V also animates a picture: a product photo, a character, a frame.

## 2. Shot list

Plan 3 to 6 shots, each one idea and at most 5 seconds. A classic order: an establishing wide shot, then a closer
shot on the subject, then the action or payoff. Vary the shot size from one shot to the next, and give each shot one
clear motion. Say the plan in one line per shot and let the user change it before you write prompts.

## 3. Write each shot

Write `shots.json` (the format is in `examples/lava-escape.json`). For each shot:

- **settings:** pick **at most 4** from `reference/vocabulary.md`, only the ones that matter for this shot. Defaults
  when nothing is asked: Day time, Medium shot or Wide shot, Center composition. Choose the light source from
  where the scene is (indoors: a window, lamps, a fire; outdoors: daylight, moonlight).
- **description:** English only, 60 to 200 words for text-to-video. Concrete and visible: who or what (look,
  clothing, number, pose, expression), where (background details), and **how things move, step by step** (if
  nothing moves, add motion: hair in the wind, smoke, clouds, a turn of the head). Never invent a subject the
  user didn't ask for, such as people in a landscape.
- **camera:** one move in plain words ("slow push-in on her face", "the camera pulls back and rises", "tracking
  shot following the car from the left"). If the shot has a camera move, leave out `angle`.
- **No mood writing** ("a breathtaking atmosphere", "a sense of wonder"): Wan can't draw a feeling. Describe what
  makes the feeling instead.
- **Style** goes first and alone (`"style": "Claymation"`). A 2D or illustrated style takes no film-lighting
  settings.
- **Skies:** write a clear deep-blue sky rather than a bright or white one, which overexposes.
- **Image-to-video** (`"image": "path.png"`, or `"@prev"` to continue from the last frame of the shot before): keep
  the description short, under about 100 words, and about **what moves and how the camera moves**. Don't
  describe what the picture already shows.

## 4. Check and fix

```bash
python3 scripts/wan_shots.py check shots.json     # FAIL lines must be fixed, WARN lines are worth a look
python3 scripts/wan_shots.py prompts shots.json   # the exact text Wan will get, shot by shot
```

Show the user the final prompts and the plan before anything renders.

## 5. Render (on the user's computer, not here)

Rendering needs an NVIDIA GPU with 24 GB or more (RTX 4090 class). A cloud session without a GPU can plan, write and
check, but not render. One-time setup on the user's machine:

```bash
git clone https://github.com/Wan-Video/Wan2.2 ~/Wan2.2 && cd ~/Wan2.2
pip install -r requirements.txt            # needs torch >= 2.4; if flash_attn fails, install the rest first and flash_attn last
pip install "huggingface_hub[cli]"
huggingface-cli download Wan-AI/Wan2.2-TI2V-5B --local-dir ~/Wan2.2/Wan2.2-TI2V-5B    # about 14 GB
```

Then write and run the render script:

```bash
python3 scripts/wan_shots.py render shots.json --wan-dir ~/Wan2.2 -o render.sh   # --chain: each shot starts from the last frame of the one before
bash render.sh                                                                   # writes shots/<id>.mp4 and the joined film
```

`--vram 80` drops the low-memory flags on an 80 GB card (faster). On a 24 GB card a 5-second shot takes several
minutes. Each shot gets its own seed (from `"seed"`); to redo one shot, change its seed or prompt and rerun only its
line from `render.sh`.

No NVIDIA GPU: the same `shots.json` prompts work on Wan's hosted Hugging Face space (Wan-AI/Wan-2.2-5B), in
ComfyUI (the `comfyui-workflow` skill builds a Wan 2.2 workflow), or as prompts for the `seedance-video` and
`kling-ai-generate-video` skills.

## 6. After

Look at each shot: wrong subject, a hand or face melting, or motion that didn't happen means that shot's prompt
said too little. Rewrite only that shot and render it again. Then add titles, music and sound with the editing
skills (`ghost-editor`, `editing-skills`, `motion-graphics-studio`).

Source: the vocabulary and rules come from Wan 2.2's own prompt rewriter (`wan/utils/system_prompt.py` in
github.com/Wan-Video/Wan2.2, Apache-2.0) and its README.
