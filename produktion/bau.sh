#!/bin/bash
# ./bau.sh videos/NN-name Ausgabe.mp4   (braucht stimme.mp3 oder stimme.wav, zeiten.json, szene.html, sfx.py)
set -e; cd "$(dirname "$0")"; V=$1; O=$2; S=$V/stimme.wav; [ -f $S ] || S=$V/stimme.mp3
python3 engine/sfx.py $V
python3 engine/render.py $V teil 0 & A=$!; python3 engine/render.py $V teil 1 & B=$!; wait $A; wait $B
printf "file p0.mp4\nfile p1.mp4\n" > $V/l.txt; D=$(python3 -c "import json;print(json.load(open('$V/zeiten.json'))['dur'])")
ffmpeg -v error -y -f concat -i $V/l.txt -i $S -i $V/sfx.wav -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=mono,loudnorm=I=-15:TP=-1.5,aresample=48000,apad=whole_dur=$D[v];[2:a]volume=0.55[s];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.85[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $D -movflags +faststart "$O"
rm -f $V/p0.mp4 $V/p1.mp4 $V/l.txt $V/sfx.wav; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$O"
