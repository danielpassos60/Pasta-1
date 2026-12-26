#!/bin/bash
# bash monta.sh xingo|escolha : renderiza em 2 partes, junta e coloca a trilha -> build/final/NOME.mp4
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); v=$1; for i in 0 1; do rm -f build/p/${v}_0$i.mp4; node render.js $v $i 2 < /dev/null & done; wait
for i in 0 1; do echo "file 'p/${v}_0$i.mp4'"; done > build/lp_$v.txt
ffmpeg -y -v error -f concat -safe 0 -i build/lp_$v.txt -i build/som_$v.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest build/final/$v.mp4 < /dev/null
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames:format=duration,size -of csv=p=0 build/final/$v.mp4; echo FIM $v
