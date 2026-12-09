#!/bin/bash
# Usage: frames2mp4.sh <frames_dir> <out.mp4> [step=2]
# Frames are rendered every <step> frames of a 30 fps timeline at 432x768.
# Motion-interpolate back to 30 fps, upscale to 1080x1920, light sharpen + subtle grain/vignette.
set -e
D="$1"; OUT="$2"; STEP="${3:-2}"
IN_FPS=$(python3 -c "print(30/$STEP)")
ffmpeg -y -loglevel error -framerate "$IN_FPS" -pattern_type glob -i "$D/f_*.jpg" \
  -vf "minterpolate=fps=30:mi_mode=blend,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,noise=alls=4:allf=t,vignette=PI/5" \
  -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 "$OUT"
echo "$OUT"
