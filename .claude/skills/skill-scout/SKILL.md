---
name: skill-scout
description: Keeps this Claude setup current. Searches GitHub for new and rising Claude skills, plugins and MCP servers for video editing, motion graphics, animation, free AI generation, audio, YouTube and design; drops what is already installed; ranks the rest; vets the best with the reel-to-skills checklist; and adds the ones worth having. Use for "what's new in skills", "find new skills", "update my skills", "is there a better tool for X", "scout GitHub", a weekly skills check, or "شوف إيه الجديد في السكيلز".
---

# Skill scout

The goal is a setup that stays ahead: every month there are new skills for video, motion and design, and a few are
much better than what is installed. Find those few, prove they are safe, add them, and say what changed.

## 1. Scan

```bash
python3 <this folder>/scripts/scout.py --project . --days 120 --min-stars 30 --top 40
```

Topics: `video, motion, genai, audio, youtube, design` (`--topics motion,genai` to narrow; `--extra "query"` for a
specific need such as `--extra "lottie animation skill"`). It reads `.claude/settings.json`, `.claude/skills/` and
`.claude/SKILLS.md` to hide what is installed. GitHub allows about 30 searches a minute when logged in (`gh auth`
or `$GITHUB_TOKEN`) and far fewer without; the script pauses between searches.

Also check, by hand, the places new skills appear first: the official plugin marketplace
(github.com/anthropics/claude-plugins-official), github.com/anthropics/skills, and the READMEs of the most-starred
"awesome Claude skills" lists found by `--extra "awesome claude skills"`.
A good curated index to read directly: `zhuyansen/awesome-claude-video-skills` (about 180 video repos, each with a security grade). Treat its grades as hints and still run the vetting checklist.

## 2. Pick

From the table, keep a repo only if all of these hold:
- it does something the installed set can't, or clearly better (compare with `.claude/SKILLS.md`);
- it is real (README matches the code; not a landing page or a course funnel) and maintained;
- its licence allows copying, or it is a plugin installed from its own marketplace;
- it is free to use, or the paid part is an API the person already uses.

Rising fast (high stars for its age) is a good sign; a famous name with few stars is often a look-alike.

## 3. Vet and add

Use the `reel-to-skills` skill, steps 5 to 7: `reel-to-skills/reference/vetting.md` for safety, then add it as a
plugin in `.claude/settings.json` or copy it into `.claude/skills/`, and record it in `.claude/SKILLS.md`.
When a new tool replaces an installed one, say so and offer to remove the old one; don't keep two that do the same job.

## 4. Report

A short table in the person's language: what was added and why it's better, what was considered and skipped (one
reason each), and anything that needs the person (an API key, a GPU, a desktop app). Commit and push if they work
from a repo.

## Running it on a schedule

When the person asks for regular checks, set up a weekly scheduled task with this prompt:
"Run the skill-scout skill on this repo: scan, vet the best new candidates, add the clear winners on a new branch,
and report what changed and what needs my decision."
