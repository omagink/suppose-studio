#!/bin/bash
# usage: run_vo.sh DIR [DIR...]
cd /home/claude
LAST=${@: -1}
for k in $(seq 1 40); do
  for d in "$@"; do rm -f $d/vo/*.tmp.wav $d/vo/*.raw.wav; done
  HF_HUB_OFFLINE=1 /home/claude/cbenv/bin/python lf/voice_turbo.py "$@" >> lf/vo_run.log 2>&1
  grep -q "DONE $LAST" lf/vo_run.log && break
done
echo ALLDONE $LAST >> lf/vo_run.log
