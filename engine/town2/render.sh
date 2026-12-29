for s in knock call cake nine; do N=$(python3 -c "import json;print(int(json.load(open('$s.json'))['END']*30))"); H=$((N/2)); node run.mjs $s part 0 $H ${s}_a.mp4 & node run.mjs $s part $H $N ${s}_b.mp4 & wait
printf "file ${s}_a.mp4\nfile ${s}_b.mp4\n" > $s.txt; ffmpeg -v error -y -f concat -i $s.txt -i $s.m4a -c copy -shortest -movflags +faststart ${s}_final.mp4; echo DONE $s $(date +%T); done
