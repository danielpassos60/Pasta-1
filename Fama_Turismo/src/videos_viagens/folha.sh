#!/bin/bash
# tira de 6 quadros de um vídeo, com o tempo de cada um -> build/f/ID.jpg
f=$1; n=$(basename $f .mp4); IFS=, read w h r d < <(ffprobe -v error -select_streams v -show_entries stream=width,height,avg_frame_rate:format=duration -of csv=p=0 $f | paste -sd,)
a=(); for k in 0 1 2 3 4 5; do t=$(awk "BEGIN{printf \"%.1f\",$d*($k+.4)/6}"); ffmpeg -v error -y -noaccurate_seek -skip_frame nokey -ss $t -threads 1 -i $f -frames:v 1 -vf "scale=-2:300,crop='min(iw,420)':300" build/f/${n}_$k.png; [ -s build/f/${n}_$k.png ] && a+=(-label "$t" build/f/${n}_$k.png); done
montage "${a[@]}" -tile 6x1 -geometry +3+0 -pointsize 18 build/f/$n.png; convert build/f/$n.png -gravity north -background yellow -splice 0x24 -pointsize 19 -annotate +0+2 "$n  ${w}x$h  $r  ${d}s" -quality 82 build/f/$n.jpg; rm -f build/f/${n}_?.png build/f/$n.png
