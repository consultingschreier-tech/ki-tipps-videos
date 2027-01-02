#!/bin/bash
# ./bau.sh videos/NN-name Ausgabe.mp4
set -e; cd "$(dirname "$0")"
python3 engine/plan.py "$1"; python3 "$1/sound.py" "$1"; python3 engine/render.py "$1" voll
ffmpeg -v error -y -i "$1/bild.mp4" -i "$1/mix.wav" -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=8 -ar 48000 -ac 2 -c:a aac -b:a 192k -movflags +faststart "$2"
