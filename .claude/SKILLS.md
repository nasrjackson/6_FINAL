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
