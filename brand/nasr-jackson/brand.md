# nasr jackson: brand system

Channel: stories of living abroad, travel and life (غربة وسفر وحياة). Arabic, Egyptian dialect.
Feel: **calm and cinematic.** Warm light at night, slow confident motion, no shouting.
Storytelling reference: explainer-storytellers like El Da7ee7. That means a question as the hook, the story told in beats, humour between the heavy parts, and maps, archive and illustration to explain. **Take the method, never the look.** No borrowed logos, colours, characters or sound.

## Palette: "Departure"
| Token | Hex | Use |
|---|---|---|
| ink | `#0D1117` | backgrounds, deep night |
| night | `#18212C` | panels on dark |
| sand | `#F1E6D2` | text on dark, paper panels |
| amber | `#E9A23B` | **the** accent: routes, pins, highlights, one word in a title |
| teal | `#4F8A8B` | distance, sea, secondary lines, "the past" |
| stamp | `#C8553D` | passport-stamp red. Rare: warnings, a big reveal |

Rule: one accent per frame. Amber is a spotlight, not a fill colour.

## Type
- Arabic headlines: **Cairo** (700–900)
- Arabic body and captions: **IBM Plex Sans Arabic** (400/700)
- Latin wordmark, numbers, coordinates: **Rubik** (600 for the wordmark, wide tracking)
- All OFL and free for commercial use. `setup_mac.sh` installs them on the Mac.

## The motif: the route
A dashed flight path between two pins, with a light travelling along it. It is used everywhere:
- the intro (home → away)
- chapter cards (how far into the journey we are)
- end-screen background
- map animations (map-animation-skills) for real trips.

## Motion rules
- One curve: `cubic-bezier(0.22, 1, 0.36, 1)`. Fast start, long soft landing. Exits use `cubic-bezier(0.64, 0, 0.78, 0)`.
- In over 12–24 frames, out over 14–18 frames (30 fps). Nothing bounces, nothing spins.
- Arabic reads right to left, so overlays sit on the right and wipes travel right → left.
- Film grain (about 7%) plus a soft vignette on every full-frame graphic.
- Text never moves while it is meant to be read.

## Sound
- Low, warm ambient pads; oud or piano for emotional beats; city ambience under travel B-roll.
- SFX: soft whooshes on wipes, a paper or stamp hit on the location card, a light "ding" on chapter cards.
- Loudness: -14 LUFS integrated, true peak -1 dB (ffmpeg-skill).

## Captions (subtle skill)
IBM Plex Sans Arabic Bold, sand with a soft dark shadow. The current word is in amber. At most 2 lines, lower third safe area. Shorts: centred and larger.

## Thumbnails
- Face plus one big emotion, 2–4 Arabic words in Cairo 900, one word in amber.
- Dark ink or night background with warm rim light, and the route line as a subtle graphic.
- Test at 160 px wide (yt-package).

## Motion kit
Remotion project in `motion-kit/`. See its README.
