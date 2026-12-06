#!/usr/bin/env bash
# One-command setup for a fresh cloud session. Safe to re-run (skips what exists).
# Usage: bash setup.sh        then: source ~/.suppose/venv/bin/activate
set -euo pipefail
S=~/.suppose; mkdir -p "$S"
export TQDM_DISABLE=1

if ! command -v uv >/dev/null; then pip install -q --break-system-packages uv; fi
if [ ! -x "$S/venv/bin/python" ]; then
  echo "[setup] python 3.11 venv"; uv venv -q -p 3.11 "$S/venv"
fi
source "$S/venv/bin/activate"

if ! python -c "import chatterbox, faster_whisper, bpy, scipy" 2>/dev/null; then
  echo "[setup] installing packages (torch cpu, chatterbox, whisper, blender, scipy)"
  uv pip install -q --index-strategy unsafe-best-match \
    --extra-index-url https://download.pytorch.org/whl/cpu \
    chatterbox-tts "setuptools<81" faster-whisper bpy scipy soundfile numpy
fi

if [ ! -x "$S/rhubarb/rhubarb" ]; then
  echo "[setup] rhubarb lip sync"
  tmp=$(mktemp -d); curl -sfL -o "$tmp/r.zip" \
    https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.13.0/Rhubarb-Lip-Sync-1.13.0-Linux.zip
  (cd "$tmp" && unzip -q r.zip); d=$(dirname "$(find "$tmp" -name rhubarb -type f)")
  rm -rf "$S/rhubarb"; mv "$d" "$S/rhubarb"; chmod +x "$S/rhubarb/rhubarb"; rm -rf "$tmp"
fi

echo "[setup] warming model caches"
python - <<'EOF' 2>/dev/null | grep -v -i warn || true
from chatterbox.tts_turbo import ChatterboxTurboTTS
ChatterboxTurboTTS.from_pretrained(device="cpu")
from faster_whisper import WhisperModel
WhisperModel("base.en", device="cpu", compute_type="int8")
print("models ready")
EOF
echo "[setup] done. Activate with: source ~/.suppose/venv/bin/activate"
