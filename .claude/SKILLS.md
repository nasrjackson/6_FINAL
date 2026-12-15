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
Its caption names no specific skill. The closest match is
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
