# Wan 2.2's cinematic vocabulary

These are the exact terms Wan 2.2's own prompt rewriter adds to prompts (`wan/utils/system_prompt.py`,
github.com/Wan-Video/Wan2.2, Apache-2.0). The model was tuned on them, so use the spelling below. `wan_shots.py
check` rejects anything else in `settings`.

| setting | allowed values | when nothing is asked |
|---|---|---|
| `time` | Day time, Night time, Dawn time, Sunrise time | Day time |
| `light_source` | Daylight, Artificial lighting, Moonlight, Practical lighting, Firelight, Fluorescent lighting, Overcast lighting, Sunny lighting | from the scene: indoors or outdoors, and name where the light comes from (a window, a lamp) in the description |
| `light_intensity` | Soft lighting, Hard lighting | |
| `light_angle` | Top lighting, Side lighting, Underlighting, Edge lighting | |
| `color` | Warm colors, Cool colors, Mixed colors | |
| `shot_size` | Extreme close-up shot, Close-up shot, Medium close-up shot, Medium shot, Medium wide shot, Wide shot, Extreme wide shot | Medium shot or Wide shot |
| `angle` | Over-the-shoulder shot, Low angle shot, High angle shot, Dutch angle shot, Aerial shot, Overhead shot | leave it out when the shot has a camera move |
| `composition` | Center composition, Balanced composition, Right-heavy composition, Left-heavy composition, Symmetrical composition, Short-side composition | Center composition |

## The rules Wan's rewriter follows

1. Keep the user's subject and action. Add **at most 4** of the settings above, only those that help.
2. Fill in the subject: appearance, expression, number, pose. Add background detail. Never add a subject that
   wasn't there (no people in a landscape).
3. No mood or literary lines about atmosphere or feeling.
4. Describe how each action happens. If nothing moves, add motion, including in the background (clouds drift,
   leaves move in the wind).
5. No style asked: add none. A style asked: it goes first. A 2D or illustrated style gets no film-lighting terms.
6. A sky becomes a clear deep-blue sky, to avoid overexposure.
7. English, about 60 to 200 words.

For image-to-video, its rewriter keeps the prompt about the **motion and the camera moves** ("the camera pulls
back", "the camera moves left then pushes in") and drops what the image already shows, in under about 100 words.

## Camera moves that read well

push-in / slow push-in, pull back, pan left / right, tilt up / down, tracking shot (following the subject),
orbit around the subject, crane up / rising shot, handheld, static locked-off shot. One move per shot.

## Examples from Wan's own guide

- *Edge lighting, medium close-up shot, daylight, left-heavy composition.* A young girl around 11-12 years old sits
  in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with
  hair in twin braids, smiling while cross-legged and gently touching wild flowers beside her. The donkeys have
  perked ears, curiously gazing toward the camera. Sunlight bathes the field.
- *Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle.* An eye-level close-up of a
  woman indoors wearing brown clothes, a colorful necklace and a pink hat. She sits on a charcoal-gray chair, hands
  on a black table, eyes looking left of camera while her mouth moves and her left hand gestures up and down. White
  candles with yellow flames sit on the table.

## TI2V-5B facts

720p: 1280x704 (horizontal) or 704x1280 (vertical) only. 24 fps, 121 frames (about 5 s) per clip; frame counts
must be 4n+1. Defaults: 50 steps, guide scale 5.0, shift 5.0. Runs on 24 GB VRAM with `--offload_model True
--convert_model_dtype --t5_cpu`. Model: Wan-AI/Wan2.2-TI2V-5B on Hugging Face (Apache-2.0, about 14 GB).
