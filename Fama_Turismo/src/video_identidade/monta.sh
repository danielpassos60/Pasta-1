#!/bin/bash
# Gera o vídeo final: 4 partes em paralelo, junta e coloca a trilha. Uso: bash monta.sh [partes, ex.: "1"]
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); mkdir -p build/p build/final; for i in ${1:-0 1 2 3}; do rm -f build/p/0$i.mp4; node render.js $i 4 & done; wait
for i in 0 1 2 3; do echo "file 'p/0$i.mp4'"; done > build/lp.txt
ffmpeg -y -v error -f concat -safe 0 -i build/lp.txt -i build/som.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest "build/final/Video_Fama_de_cara_nova.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,nb_frames:format=duration,size -of csv=p=0 build/final/*.mp4
