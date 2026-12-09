#!/bin/bash
# fixloud.sh in.mp4 : bring integrated loudness to about -14 LUFS (video copied), then QA
IN="$1"; T=${2:--14}
I=$(ffmpeg -hide_banner -i "$IN" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round($T-($I),2))")
ffmpeg -v error -y -i "$IN" -c:v copy -af "volume=${G}dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "${IN%.mp4}.tmp.mp4" && mv "${IN%.mp4}.tmp.mp4" "$IN"
echo "loudness $I -> +$G dB"
