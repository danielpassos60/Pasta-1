#!/bin/bash
# Gera todas as poses em alta e a animação do vídeo. Uso: bash tudo.sh
cd "$(dirname "$0")"; mkdir -p build/alta build/anima
pose(){ for f in "$@"; do P=${f%+*}; X=; [ "$f" != "$P" ] && X=fecha; O=build/alta/$P${X:+_fecha}.png; [ -f $O ] || python3 -W ignore mascote.py $P $O 1100 22 $X 2>&1 | grep -E "ok|Error|line "; done; }
pose oi oi+ praia embarque embarque+ celular comemora & 
pose aponta aponta+ pensa pensa+ pisca motorista celular+ dorme &
wait; python3 -W ignore mascote.py anima build/anima 800 16 2>&1 | grep -E "quadro|Error|line "; echo FIM
cd "$(dirname "$0")/../onibus3d"; mkdir -p build/gira build/estrada
o(){ python3 -W ignore onibus3d.py "$@" 2>&1 | grep -E "s$|Error|line "; }
o perto build/perto.png 1400 1400 32; o lado build/lado.png 1920 1000 32; o tras build/tras.png 1500 1500 32; o frente build/frente.png 1500 1500 32
python3 -W ignore logo3d.py build/logo 900 14 2>&1 | grep -E 'Error|line |logo 59'
o gira build/gira 960 960 14; o estrada build/estrada 1080 1920 14; echo FIM TUDO
