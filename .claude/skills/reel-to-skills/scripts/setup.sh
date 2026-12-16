#!/usr/bin/env bash
# One-time setup for reel-to-skills: checks ffmpeg, makes .venv with faster-whisper, downloads the Whisper model.
# Safe to run again.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null || {
  echo "ffmpeg is missing. Mac: brew install ffmpeg | Ubuntu: sudo apt install ffmpeg | Windows: winget install ffmpeg"; exit 1; }
PY=$(command -v python3) || { echo "python3 is missing"; exit 1; }
if [ ! -x "$HERE/.venv/bin/python" ]; then
  echo "making .venv"
  "$PY" -m venv "$HERE/.venv"
fi
"$HERE/.venv/bin/python" -m pip install -q --upgrade pip
"$HERE/.venv/bin/python" -m pip install -q faster-whisper numpy
"$HERE/.venv/bin/python" "$HERE/reel_transcribe.py" --download-only
echo "ready: $HERE/.venv/bin/python $HERE/reel_transcribe.py <audio.wav ...>"
