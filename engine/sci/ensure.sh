#!/bin/bash
# ensure.sh DIR : keep gen.py running for DIR until GEN DONE
D=$1
grep -q "GEN DONE" $D/gen.log 2>/dev/null && { echo done; exit 0; }
pgrep -f "gen.py $D" >/dev/null || (cd /home/claude/sci && HF_HUB_OFFLINE=1 nohup /home/claude/cbenv/bin/python gen.py $D >> $D/gen.log 2>&1 &)
ls $D/img | wc -l
