#!/bin/bash
# Rebuild ONLY the opening shot of a finished premium video (hook fix, 2026-12-10).
# Usage: hook_splice.sh <episode_dir> <opener_frames_dir> <orig.mp4> <cut_s> <out.mp4> [hit_vol=0.5]
#  - <opener_frames_dir>: frames 1..cut rendered with PV_FRAMES (same scene, same seeds, so the seam matches)
#  - captions.ass in <episode_dir> must already hold the NEW opener text (run pipeline/recap.py first)
#  - opener: zoom punch (1.22x -> 1x in 0.35 s) + short brightness flash on frame 0 + extra hit SFX at 0
#  - everything after <cut_s> (a camera cut) is the original finished video, untouched
set -e
EP="$1"; FR="$2"; ORIG="$3"; CUT="$4"; OUT="$5"; HV="${6:-0.5}"
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$HERE/../.."
TMP=$(mktemp -d)
bash "$HERE/frames2mp4.sh" "$FR" "$TMP/open_raw.mp4" "${STEP:-2}" >/dev/null   # STEP=1 when every frame of the opener was rendered (no blend ghosting)
ffmpeg -y -loglevel error -i "$TMP/open_raw.mp4" -t "$CUT" -vf \
 "scale=2160:3840:flags=lanczos,zoompan=z='1+0.22*pow(max(0,1-in/10.5),2)':x='iw/2-iw/zoom/2':y='(ih-ih/zoom)*0.45':d=1:s=1080x1920:fps=30,eq=brightness='0.10*max(0,1-t/0.25)':eval=frame,ass=$EP/captions.ass,setsar=1" \
 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 -an "$TMP/open.mp4"
ffmpeg -y -loglevel error -ss "$CUT" -i "$ORIG" -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 "$TMP/rest.mp4"
printf "file '%s'\nfile '%s'\n" "$TMP/open.mp4" "$TMP/rest.mp4" > "$TMP/list.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$TMP/list.txt" -c copy "$TMP/video.mp4"
ffmpeg -y -loglevel error -i "$TMP/video.mp4" -i "$ORIG" -i "$ROOT/assets/sfx/hit.wav" -filter_complex \
 "[2:a]volume=$HV,aresample=48000[h];[1:a]aresample=48000[a];[a][h]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false[m]" \
 -map 0:v -map "[m]" -c:v copy -c:a aac -b:a 192k -shortest "$OUT"
rm -rf "$TMP"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
mkdir -p "$EP/sheet"; rm -f "$EP/sheet/"*.jpg
# 12 evenly spaced frames + 6 frames from the first 3 s (the hook)
for i in $(seq 0 11); do ffmpeg -v error -y -ss $(python3 -c "print(round($D*($i+0.5)/12,2))") -i "$OUT" -frames:v 1 -vf scale=270:480 "$EP/sheet/s$i.jpg"; done
for i in 0 1 2 3 4 5; do ffmpeg -v error -y -ss $(python3 -c "print(round($i*0.55,2))") -i "$OUT" -frames:v 1 -vf scale=270:480 "$EP/sheet/s$((12+i)).jpg"; done
python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('$EP/sheet/s*.jpg'),key=lambda f:int(f.split('/s')[-1][:-4]))
ims=[Image.open(f) for f in fs];s=Image.new('RGB',(270*6,480*3))
[s.paste(im,((i%6)*270,(i//6)*480)) for i,im in enumerate(ims)];s.save('$EP/sheet.jpg')"
echo "OK $OUT ($D s)"
