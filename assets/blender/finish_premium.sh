#!/bin/bash
# Usage: finish_premium.sh <episode_dir> <frames_dir> <out.mp4>
# frames -> 30 fps video -> mix voice + bed + sfx.json, burn captions.ass (recap.py) -> qa -> 12-frame contact sheet
set -e
EP="$1"; FR="$2"; OUT="$3"
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$HERE/../.."
PY=${PY:-/home/claude/cbenv/bin/python}
bash "$HERE/frames2mp4.sh" "$FR" "$EP/visuals.mp4"
SFX=""; [ -f "$EP/sfx.json" ] && SFX="--sfx $EP/sfx.json"
LN_LRA=${LN_LRA:-20} BED_VOL=${BED_VOL:-0.22} $PY "$ROOT/pipeline/finish.py" "$EP" "$EP/visuals.mp4" "$OUT" $SFX || { bash "$HERE/fixloud.sh" "$OUT"; $PY "$ROOT/pipeline/qa.py" "$OUT"; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
mkdir -p "$EP/sheet"
for i in $(seq 0 11); do ffmpeg -v error -y -ss $(python3 -c "print(round($D*($i+0.5)/12,2))") -i "$OUT" -frames:v 1 -vf scale=270:480 "$EP/sheet/s$i.jpg"; done
$PY -c "
from PIL import Image;import glob
fs=sorted(glob.glob('$EP/sheet/s*.jpg'),key=lambda f:int(f.split('/s')[-1][:-4]))
ims=[Image.open(f) for f in fs];s=Image.new('RGB',(270*6,480*2))
[s.paste(im,((i%6)*270,(i//6)*480)) for i,im in enumerate(ims)];s.save('$EP/sheet.jpg')"
echo "OK $OUT ($D s)"
