#!/bin/bash
# ./monta.sh N -> build/video_N.mp4 (sem música) e build/capa_N.jpg (2160x3840, para os stories)
cd "$(dirname "$0")"; for i in 0 1 2 3; do node render.js $1 $i 4 & done; wait
for i in 0 1 2 3; do echo "file 'p/$1_0$i.mp4'"; done > build/m_$1.txt
ffmpeg -y -v error -f concat -safe 0 -i build/m_$1.txt -c copy -movflags +faststart build/video_$1.mp4
