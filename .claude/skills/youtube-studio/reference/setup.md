# Machine setup, keys and costs

## What installs itself
Opening this repo in Claude Code and trusting it offers:
- the plugins listed in `.claude/settings.json`;
- the MCP servers in `.mcp.json`.

The vendored skills in `.claude/skills/` work right away.

## Base tools (any machine)
| Tool | Why | Install |
|---|---|---|
| ffmpeg 6.1+ | everything | `sudo apt install ffmpeg` / `brew install ffmpeg` / `winget install ffmpeg` |
| Node 20+ | Remotion, hyperframes, gsap, MCPs | nodejs.org or `nvm` |
| uv / uvx | Python MCPs, local-tts venvs | `pip install uv` (or the official installer) |
| Python 3.10+ | scripts, faster-whisper | system |
| auto-editor | silence cut, export to editors | `pip install auto-editor` |
| Fonts | Arabic captions | Noto Naskh Arabic, Noto Kufi Arabic, Cairo (Google Fonts, OFL) |

## GPU tools (NVIDIA)
| Tool | VRAM | Notes |
|---|---|---|
| Wan 2.2 TI2V-5B | 24 GB with the offload flags; 8 GB through ComfyUI GGUF | see `wan-director` |
| ComfyUI + comfy plugin | 8–24 GB | `npm i -g comfyui-mcp` before the first use, so the MCP doesn't time out. Set COMFYUI_HOST/PORT if ComfyUI isn't on localhost:8188 |
| claude-music (ACE-Step 1.5) | 8 GB+ | Not auto-installed because its plugin name is reserved. On the GPU machine: `git clone https://github.com/AgriciDaniel/claude-music && cd claude-music && bash install.sh`. It installs to ~/.claude/skills and downloads about 5 GB. Read install.sh first: it runs the uv installer via curl. |
| Chatterbox TTS (voice clone) | CUDA | through `local-tts` (Kokoro runs on CPU) |
| Mirli / soundbox (sfx, songs, 45 TTS) | GPU recommended | Desktop app from github.com/mirli-ai/soundbox. Then run `claude mcp add --transport http mirli http://127.0.0.1:17494/mcp`. Stable Audio sfx are allowed only under $1M revenue. |

No GPU: use the `huggingface` MCP. Sign in when it asks, then turn on Spaces at hf.co/settings/mcp (FLUX.1-schnell, Qwen-Image, Kokoro and others). The free daily ZeroGPU quota applies.

## Apps on the user's computer (optional)
- **DaVinci Resolve Studio:**
  - `/plugin marketplace add samuelgursky/davinci-resolve-mcp`
  - `/plugin install davinci-resolve-mcp@davinci-resolve-mcp`
  - The free Resolve works only partly.
- **Premiere Pro:** hetpatel-11/Adobe_Premiere_Pro_MCP (needs its CEP panel).
- **Intel Macs:** `cryptography` 51 has no Intel-Mac wheel, so uv tries to build it and fails (the MCP shows CONNECTION_CLOSED). That is why `.mcp.json` runs the uvx servers with `--with cryptography<47`.
- **Final Cut Pro:** already set up. It is the `final-cut` MCP in `.mcp.json` plus the `fcpxml` and `fcp-*` skills.
  - The first time Claude pushes a timeline, macOS asks whether Terminal may control Final Cut Pro. Click Allow. If you missed it, go to System Settings > Privacy & Security > Automation.
  - Getting a cut out of FCP: File > Export XML, then give Claude the .fcpxml file.
  - auto-editor can also go straight to FCP: `auto-editor clip.mp4 --export final-cut-pro`, then open the .fcpxml in FCP.
- **After Effects:** Dakkshin/after-effects-mcp (MIT). Clone it, run `npm install && npm run build`, and install its ScriptUI bridge panel in AE. Then add `node <path>/build/index.js` as an MCP server.
- **Blender:** install it from blender.org. The blender-agent-skills run headless.
- **Long-form YouTube workspace:** `git clone https://github.com/hassancs91/claude-youtube-editor` as its own project. It covers clean-cut, clean-audio, a Remotion beats pass, an sfx pass, 3 thumbnail bets and brand setup.

## Keys (all optional; set them as environment variables, never commit them)
| Variable | Used by | Get it |
|---|---|---|
| `YOUTUBE_API_KEY` | youtube-research MCP (read-only search, stats, transcripts) | Google Cloud console: enable YouTube Data API v3, then create an API key. Free quota is 10k units a day. |
| `YOUTUBE_MCP_CLIENT_SECRET` | youtube-studio MCP (upload, analytics, comments) | Google Cloud: OAuth client (Desktop). Path to client_secret.json. |
| `ELEVENLABS_API_KEY` | ai-voiceover, some b-roll skills | Paid. local-tts is the free path. |
| `CIVITAI_API_TOKEN` | comfy plugin model downloads | civitai.com account |
| HF login | huggingface MCP | huggingface.co (free) |

Uploads, edits and comment posts through youtube-studio always ask first, and deletes are blocked (`.claude/settings.json` → permissions).

## Cloud session limits
- No GPU in the cloud.
- The network allowlist blocks some hosts, for example remocn.dev and parts of HF.
- The Studio UI needs the Chrome connector on the user's computer.

Plan, script and write code in the cloud. Render on the user's machine.
