# Skills and plugins added from Instagram reels

## Reel 1: "5 free Claude Code add-ons from GitHub" (@mutqintech)

| # | From the reel | Source | How it's installed |
|---|---|---|---|
| 1 | **Ponytail**: about 45% fewer tokens | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Plugin, enabled in `settings.json` |
| 2 | **Agent Reach**: 14 platforms with no paid API | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Skill in `skills/agent-reach/` (the CLI needs a separate install, see below) |
| 3 | **Unslop**: clean design instead of the AI look | [heydamir/unslop](https://github.com/heydamir/unslop) | Plugin, enabled in `settings.json` |
| 4 | **Elephant Goldfish** (Google): independent review that catches bugs early | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Plugin, enabled in `settings.json` |
| 5 | **Claude Code Setup** (official, Anthropic): suggests the best setup for your project | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) | Plugin, enabled in `settings.json` |

## Reel 2: "Wan 2.2 makes AI video free on your computer" (@reelsuniai)

The reel is about Alibaba's open-source **Wan 2.2** video model, with Claude acting as the film director.
The full video (and its Arabic copy, reel 5) names no skill: it shows Wan2.2-TI2V-5B on Hugging Face, with Claude
turning an idea into shots (shot size, light source, light type, camera move). That part is now the custom
**`wan-director`** skill in `skills/wan-director/`, built from Wan 2.2's own prompt guide: Claude plans the shots, writes
them in Wan's vocabulary, checks them, and writes a render script for a 24 GB GPU. Also added as a helper:
[comfyui-workflow-skill](https://github.com/LingyiChen-AI/comfyui-workflow-skill) (MIT), which turns a
plain-language request into ComfyUI workflows, including Wan 2.2 txt2vid, img2vid and motion transfer.
It's in `skills/comfyui-workflow/`. Running the workflows needs ComfyUI and a capable local GPU. This cloud container has no GPU, so generate on your own machine.

## Notes

- The first time you open this repo, Claude Code asks you to trust it and install the plugins listed in `settings.json`.
- **Ponytail** runs hooks on session start and on each prompt, all local. After each turn it writes a CSV of token use to
  `~/.config/ponytail/band/`. Its optional webhook stays off unless you set a URL.
- **Agent Reach CLI:** the skill drives the `agent-reach` command. Install it only from the project's own guide,
  https://github.com/Panniantong/Agent-Reach/blob/main/docs/install.md. The PyPI package named `agent-reach` is NOT this project.
  The CLI runs a headless browser and can copy a site's login from your Chrome, so read its guide first.

## Reel 3: "Claude can run your YouTube channel for you now" (@pedrambuilds)

The reel's skill pack is [pedrambuilds/youtube-agent-skill](https://github.com/pedrambuilds/youtube-agent-skill) (MIT).
It's a plugin, enabled in `settings.json` as `youtube-agent@youtube-agent-skill`. It has 12 skills:

| Skill | What it does |
|---|---|
| `/yt-script` | A whole script in your voice. Reads your retention notes first. |
| `/yt-hook` | Three 15-second openings |
| `/yt-title` | Ten titles from 30 formulas, checked and ranked, top three marked for Test & compare |
| `/yt-thumb` | Three 1280x720 thumbnails made from your video's frames (needs ffmpeg) |
| `/yt-shorts` | Five vertical Shorts with burned-in captions from one long video (needs ffmpeg) |
| `/yt-seo` | Description, chapters, tags and hashtags, checked against YouTube's rules |
| `/yt-reply` | Drafts replies to your Studio comments. Posts only after you say yes. |
| `/yt-retention` | Finds the second viewers leave each video, works out why, and saves fixes for the next script |
| `/yt-stats` | Weekly report from Studio |
| `/yt-ideas` | Ideas from outlier videos in your niche |
| `/yt-plan` | Your upload week, timed to when your viewers are online |
| `/yt-human` | Strips AI tells from any draft |

**The Chrome step from the reel:** `/yt-retention`, `/yt-reply`, `/yt-stats`, `/yt-plan` and `/yt-ideas` work inside
YouTube Studio through the Claude in Chrome connector. In the Claude app go to **Customize, then Connectors, then Chrome**,
and sign in to YouTube in that Chrome. That runs on your own computer: a cloud session can't open your Studio.
The skills save your voice, channel profile and notes in `~/.claude/youtube/`.

## Reel 4: "Claude can't edit videos" (@eightsenses.media)

The reel shows Eight Senses' own video-editing skills: one raw talking-head clip becomes an edit with a 3D camera, words
behind the speaker, a carousel of edits, sound effects and music. Those skills are **paid** ("AI Video Editing Bundle",
4 skills, Gumroad) and aren't on GitHub, so they're not here. Instead, three free MIT-licensed skills that do the same
job were checked and added:

| Skill | Source | How it's installed | Best for |
|---|---|---|---|
| `editing-skills` (11 skills: `/behind-the-person`, `/orbit-reel`, `/trial-reels`, `/explainer`, `/split-screen`, `/ranking-list`, `/storytelling`, `/shape-shift`, `/picture-stack`, `/scene-switch`, `/visual-notes`) | [artemnovitckii/claude-editing-skills](https://github.com/artemnovitckii/claude-editing-skills) | Plugin, enabled in `settings.json` | Ready-made reel layouts: graphics behind you, 3D orbiting cards, split screen |
| `facecammaxxing` | [aaksa/facecammaxxing](https://github.com/aaksa/facecammaxxing) | Copied to `skills/facecammaxxing/` (demo videos left out) | Closest to the reel: 22 Remotion + GSAP + Three.js effects, with text and 3D props behind your head that track your face |
| `ghost-editor` | [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) | Copied to `skills/ghost-editor/` (README GIFs left out) | Full edit: raw take in, finished reel out, best takes, captions, SFX, B-roll, 21 styles |

**Setup on your computer** (they render locally and need ffmpeg and Node, so they won't render in a cloud session):
- editing-skills: `bash kit/setup.sh` in the plugin folder (add `--cutout` for behind-the-person). Transcription needs your own free `GROQ_API_KEY`, and the clip's audio is sent to Groq.
- facecammaxxing: `bash .claude/skills/facecammaxxing/scripts/setup.sh` (makes its venv and downloads three open models).
- ghost-editor: follow `.claude/skills/ghost-editor/docs/INSTALL.md` from step 2 (`scripts/doctor.sh`, then `scripts/library_restore.py` for about 60 MB of free sound effects and music). A Gemini key is optional (B-roll check, frames are sent to Google). Posting through Zernio is optional and always waits for your yes.

**Changes to the copied files:** ghost-editor's skill paths now point at this project folder. Its `scripts/update.sh`
refuses to run in this copy, because it would otherwise run `git fetch` and `merge` on this repo. To update either copied
skill, copy it again from GitHub.


## Reel 5: Wan 2.2 in Arabic (@uveyd_tech)

The same story as reel 2 (Higgsfield $129 a month vs. Wan 2.2 free on your own computer, with Claude as the director).
Covered by `wan-director` and `comfyui-workflow`.

## Reel 4, effect by effect

What the reel's on-screen code does, and the installed skill that gives the same result:

| In the reel | Installed equivalent |
|---|---|
| `Camera3D(stations=9, parallax, motion_blur)`: a camera that flies between scenes | `/orbit-reel` and `/scene-switch` (editing-skills); facecammaxxing `lean-in`, `slow-push`, `over-the-shoulder` |
| `Bounce(whole_word, spring=1.3, wobble)`: words that bounce in behind the speaker | facecammaxxing `text-behind`, `kinetic-caption`, `backdrop-word`; `/behind-the-person` |
| `BlueDifference("Generic","Claude","Editor")`: accent words | facecammaxxing `kinetic-caption` (two typefaces); ghost-editor `kinetic` preset |
| `Timeline(tracks=3)` and `Carousel(cards=8)`: an edit timeline and a carousel of reels | facecammaxxing `carousel-spin`, `orbit`, `window-cards` |
| `sfx.json` and music | ghost-editor (SFX table, music beds, `scripts/library_restore.py`) |

Full transcripts and screen notes for all five reels: `.claude/reels/transcripts.md`.

## Built here: `reel-to-skills`

Send it videos or reel links and it does the whole loop used on reels 1 to 5: captions from Instagram's public embed
page, frame sheets every 1.5 s, Whisper transcripts (Arabic, English and more), zoom on small on-screen text, then
find each tool on GitHub, vet it (`skills/reel-to-skills/reference/vetting.md`), install or build it, and record it
here. One-time setup on a new machine: `bash .claude/skills/reel-to-skills/scripts/setup.sh` (ffmpeg needed; the
Whisper model is about 1.6 GB).
