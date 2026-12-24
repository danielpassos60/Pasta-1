# tira de 6 quadros de um recorte, com o tempo de cada um
f=$1; n=$(basename $f .mp4); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
for k in 0 1 2 3 4 5; do t=$(python3 -c "print(round($d*($k+.4)/6,1))"); ffmpeg -v error -y -ss $t -i $f -frames:v 1 -vf "scale=300:300:force_original_aspect_ratio=decrease,pad=300:300:(ow-iw)/2:(oh-ih)/2:gray" build/f/${n}_$k.png; convert build/f/${n}_$k.png -gravity north -fill yellow -undercolor black -pointsize 20 -annotate 0 "$n ${t}s" build/f/${n}_$k.png; done
convert build/f/${n}_?.png +append build/f/$n.jpg; rm build/f/${n}_?.png
