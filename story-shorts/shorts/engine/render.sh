#!/bin/bash
# usage: engine/render.sh DIR END_SECONDS  -> DIR/video.mp4 (3 parallel parts)
D=$1; N=$(python3 -c "print(int(round($2*30)))"); A=$((N/3)); B=$((2*N/3))
python3 engine/core.py part $D 0 $A 8801 $D/p0.mp4 > $D/p0.log 2>&1 &
python3 engine/core.py part $D $A $B 8802 $D/p1.mp4 > $D/p1.log 2>&1 &
python3 engine/core.py part $D $B $N 8803 $D/p2.mp4 > $D/p2.log 2>&1 &
wait
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\n" > $D/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -c copy $D/video.mp4 && echo RENDERED $D
