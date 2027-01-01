#!/usr/bin/env bash
# OMEGA installer: CHECK by default. Installs nothing without --install-light.
set -euo pipefail
MODE="${1:---check}"
echo "OMEGA capability check (mode: $MODE)"
for cmd in python3 node npm ffmpeg ffprobe git blender godot piper whisper-cli yt-dlp; do
  if command -v "$cmd" >/dev/null 2>&1; then echo "FOUND   $cmd $(command -v "$cmd")"; else echo "MISSING $cmd (optional unless core)"; fi
done
python3 -c "import importlib.util; [print(('FOUND   py:'+m) if importlib.util.find_spec(m) else ('MISSING py:'+m+' (optional)')) for m in ['PIL','cv2','numpy','librosa','faster_whisper','mediapipe','scenedetect','moviepy','manim','demucs','paddleocr']]"
mkdir -p 01_INPUT_REFERENCES/transcripts 01_INPUT_REFERENCES/videos 01_INPUT_REFERENCES/audios
if [ "$MODE" = "--install-light" ]; then
  echo "Installing LIGHT core only: Pillow + pytest (user site)."
  python3 -m pip install --user Pillow pytest
elif [ "$MODE" != "--check" ]; then
  echo "Unknown mode. Use --check or --install-light. Heavy engines are never blind-installed."; exit 2
fi
echo "Done. Heavy engines: approve size+hardware+licence first."
