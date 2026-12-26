#!/bin/bash
# ./folha_v.sh N -> build/fv_N.jpg: o meio de cada corte, para conferir o vídeo inteiro de uma vez
mkdir -p build/fv; ls build/c/$1_*.mp4 | xargs -P 4 -I{} sh -c 'n=$(basename {} .mp4); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 {}); ffmpeg -v error -y -ss $(python3 -c "print($d*.5)") -i {} -frames:v 1 -vf scale=216:-2 build/fv/$n.jpg'
montage -label '%t' build/fv/$1_*.jpg -tile 11x -geometry +3+3 -pointsize 15 build/fv_$1.jpg
