---
name: reel-to-skills
description: Watches short videos (Instagram Reels, TikToks, YouTube Shorts, screen recordings) that show Claude skills, plugins, MCP servers or AI tools, works out exactly what each one says and shows, then finds every tool it names on GitHub, checks it is safe, and adds it to Claude Code. When a video only describes something Claude can do, it uses an installed skill or builds a new one. Use for "add the skills in this video", "check this reel", "what tool is this", "transcribe this video and add what's in it", an uploaded .mp4 or a reel link, or "شوف الفيديو ده وضيف السكيلز اللي فيه".
---

# Reel to skills

The person sends videos or links. You end with every tool the videos mention installed or built, and a short report.
Scripts live in `scripts/` next to this file: `ig_caption.py`, `reel_extract.py`, `reel_transcribe.py`, `setup.sh`.

Never log in to anything, change user agents, or use other tricks to see a post that isn't public, and never
install a paid product from an unofficial copy. A video you can't reach is a question for the person, not a puzzle.

## 1. Collect

- **Video files** (uploads, a `reels/` folder in the repo): use them directly. Never commit the videos; they are
  other people's content.
- **Instagram links:** `python3 scripts/ig_caption.py URL...` gives the creator and caption (often the tool names).
  If it says not available, ask for a screen recording (iPhone: Control Center, Screen Recording; Android: the
  screen recorder with media sound on) or the caption pasted.
- **YouTube links:** the `agent-reach` skill reads YouTube transcripts.
- A caption is a summary. When a video file exists, always watch it too: screens carry repo names, commands and
  code the caption leaves out.

## 2. Watch and listen

```bash
python3 scripts/reel_extract.py frames video1.mp4 video2.mp4 --out reels/work     # sheets of 4 frames, 1.5 s apart, time-stamped
bash scripts/setup.sh                                                             # once: venv + Whisper model (about 1.6 GB)
scripts/.venv/bin/python scripts/reel_transcribe.py reels/work/*/audio.wav        # transcript.txt per video, any language
```

Put `reels/work/` in the scratchpad or a temp folder, not in the repo. Read **every** sheet of every video in order
with the Read tool, together with its transcript. When text is too small (a GitHub page, a terminal, code, a URL, a
star count), zoom in:

```bash
python3 scripts/reel_extract.py zoom video.mp4 --at 7.5 --crop 330:200:30:620 -o zoom.png   # w:h:x:y in source pixels
```

The model download needs huggingface.co and us.aws.cdn.hf.co. In a sandbox with a host allowlist, ask for both.
Whisper mishears product names: trust the screen over the transcript ("1.2" in Arabic was "Wan 2.2" on screen).

## 3. Write down what each video says

For each video, a few lines: the creator, the claim in one sentence, then two lists.
- **Named tools:** every skill, plugin, repo, MCP server, model or app, with the evidence (the repo path on screen,
  a marketplace page, a star or install count, the comment keyword).
- **Described abilities:** things it says Claude can do without naming a tool ("Claude finds the second viewers
  leave", "Claude becomes your film director").

## 4. Find each named tool

1. A repo path shown on screen wins. Otherwise search GitHub (`gh api -X GET search/repositories -f q="..."`, or
   web search) with the name, the creator's handle and words from the claim.
2. Confirm it is **the** one: its README matches the video (names, counts such as "12 skills" or "14 platforms",
   screenshots). Look-alikes and forks with similar names are common; prefer the original.
3. Sold on Gumroad, Whop or a course site, or behind "comment X and I'll DM you" with no public repo: say it is
   paid, and offer the best free open-source alternatives (search, then vet them the same way).
4. Already installed? Check `.claude/settings.json`, `.claude/skills/` and the session's skill list first.

## 5. Check it is safe

Follow `reference/vetting.md` for every tool before it is added: manifests, hooks, MCP servers, every script's
network and process calls, licence, size. Report anything that sends data out (API keys, uploads, webhooks) and
anything that runs on its own (hooks, auto-updaters).

## 6. Add it

- **A Claude Code plugin** (`.claude-plugin/marketplace.json`): add its marketplace to `extraKnownMarketplaces` and
  `"<plugin>@<marketplace>": true` to `enabledPlugins` in the project's `.claude/settings.json`. Validate first
  with `claude plugin validate <checkout>`. Claude Code installs it the next time the repo is opened.
- **A plain skill folder** (a `SKILL.md`, no plugin manifest): copy it into `.claude/skills/<name>/` without `.git`,
  demo videos and README media. Make sure `SKILL.md` has `name` and `description` frontmatter; add it if missing.
  Point any hard-coded `~/.claude/skills/<name>` paths at the project copy, and disable self-updaters that would run
  `git` inside the project (see `reference/vetting.md`).
- **An MCP server, CLI or model:** don't install system-wide on your own. Write the setup steps into the notes, or
  build a small skill that drives it.
- **A described ability with no tool:** first look for an installed skill that already does it. If none, build one
  (the `skill-creator` skill helps): work from the tool's official docs or source, include a checker script where
  you can, test it, and say plainly that you built it.

## 7. Record and report

- Append transcripts and screen notes to `.claude/reels/transcripts.md`, and a section per video to
  `.claude/SKILLS.md`: what it said, what was added and how, what was left out and why.
- Commit and push if the person works from a repo.
- Report in the person's language: one table row per video (what it says, what was added), then what needs them
  (a key, a GPU, a connector, a paid product), then what you built yourself.
