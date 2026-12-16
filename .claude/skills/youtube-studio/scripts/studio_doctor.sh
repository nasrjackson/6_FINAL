#!/usr/bin/env bash
# Reports which production tools this machine can run. Read-only: installs nothing.
set -u
ok()   { printf '  \033[32mOK\033[0m   %-16s %s\n' "$1" "$2"; }
miss() { printf '  \033[33m--\033[0m   %-16s %s\n' "$1" "$2"; }
ver()  { "$@" 2>&1 | head -1 | cut -c1-60; }

echo "== Core"
for t in ffmpeg ffprobe node npm npx python3 uv uvx git; do
  if command -v "$t" >/dev/null 2>&1; then ok "$t" "$(ver "$t" --version)"; else miss "$t" "not found"; fi
done
if command -v ffmpeg >/dev/null 2>&1; then
  v=$(ffmpeg -version | head -1 | sed -E 's/ffmpeg version n?([0-9]+\.[0-9]+).*/\1/')
  case "$v" in [0-5].*|6.0) miss "ffmpeg>=6.1" "found $v (ffmpeg-skill wants 6.1+)";; esac
fi

echo "== Editing / animation"
for t in auto-editor manim blender; do
  if command -v "$t" >/dev/null 2>&1; then ok "$t" "$(ver "$t" --version)"; else miss "$t" "optional"; fi
done
python3 -c "import faster_whisper" 2>/dev/null && ok faster-whisper "python module" || miss faster-whisper "optional (reel-to-skills has its own venv)"

echo "== GPU"
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2>/dev/null | while read -r l; do ok GPU "$l"; done
elif [ "$(uname)" = Darwin ]; then
  system_profiler SPDisplaysDataType 2>/dev/null | awk -F': ' '/Chipset Model|VRAM/{print $2}' | paste - - 2>/dev/null | while read -r l; do miss GPU "$l (not NVIDIA: no CUDA, so Wan/ComfyUI are impractical; Blender uses Metal)"; done
  [ "$(uname -m)" = arm64 ] && echo "  Apple Silicon: ComfyUI runs on MPS (slow for video); MLX tools work"
else
  miss GPU "no NVIDIA GPU: use code-rendered styles (C/D/E/G) or the huggingface MCP"
fi
if [ -d /Applications ]; then
  for a in "Adobe Premiere Pro" "Adobe After Effects" "DaVinci Resolve" "Final Cut Pro" "Blender"; do
    ls -d /Applications/"$a"*  >/dev/null 2>&1 && ok app "$a installed (MCP bridge available, see setup.md)"
  done
fi
host=${COMFYUI_HOST:-127.0.0.1}; port=${COMFYUI_PORT:-8188}
if command -v curl >/dev/null 2>&1 && curl -s -m 2 "http://$host:$port/system_stats" >/dev/null 2>&1; then
  ok ComfyUI "running at $host:$port"
else
  miss ComfyUI "not reachable at $host:$port"
fi

echo "== Fonts (Arabic captions)"
if command -v fc-list >/dev/null 2>&1; then
  n=$(fc-list :lang=ar family 2>/dev/null | wc -l)
  [ "$n" -gt 0 ] && ok arabic-fonts "$n families" || miss arabic-fonts "install Noto Naskh/Kufi Arabic or Cairo"
else
  miss fc-list "cannot check fonts"
fi

echo "== Keys (set = present, value not shown)"
for k in YOUTUBE_API_KEY YOUTUBE_MCP_CLIENT_SECRET ELEVENLABS_API_KEY CIVITAI_API_TOKEN HF_TOKEN; do
  if [ -n "${!k:-}" ]; then ok "$k" "set"; else miss "$k" "not set"; fi
done

echo "== Privacy switches"
[ "${HYPERFRAMES_NO_TELEMETRY:-}" = 1 ] && ok hyperframes "telemetry off" || miss hyperframes "telemetry env not set in this shell (settings.json sets it for Claude)"

echo "== Suggestion"
if command -v nvidia-smi >/dev/null 2>&1; then
  echo "  GPU found: styles A-H all possible; Wan/ComfyUI for faceless AI film."
else
  echo "  No NVIDIA GPU: talking head (A), explainer (C), motion graphics (D), manim (E), 3D (F, Blender), data (G), Shorts (H)."
  echo "  Faceless AI footage (B): huggingface MCP or a rented GPU."
fi
