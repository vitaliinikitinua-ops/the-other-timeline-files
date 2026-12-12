#!/bin/bash
# usage: engine/render.sh DIR END_SECONDS [PARTS=3]  -> DIR/video.mp4 (parallel parts, one Chrome each)
D=$1; P=${3:-3}; N=$(python3 -c "print(int(round($2*30)))")
rm -f $D/list.txt
for i in $(seq 0 $((P-1))); do
  A=$((N*i/P)); B=$((N*(i+1)/P))
  python3 engine/core.py part $D $A $B $((${PORT0:-8801}+i)) $D/p$i.mp4 > $D/p$i.log 2>&1 &
  echo "file 'p$i.mp4'" >> $D/list.txt
done
wait
ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -c copy $D/video.mp4 && echo RENDERED $D
