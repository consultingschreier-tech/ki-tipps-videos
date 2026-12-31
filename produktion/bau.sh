#!/bin/bash
# ./bau.sh videos/NN-name Ausgabe.mp4   -> Ausgabe.mp4 (Instagram, TikTok) und Ausgabe-YouTube.mp4   (braucht stimme.mp3 oder stimme.wav, zeiten.json, szene.html, sfx.py)
set -e; cd "$(dirname "$0")"; V=$1; O=$2; S=$V/stimme.wav; [ -f $S ] || S=$V/stimme.mp3
python3 engine/sfx.py $V
D=$(python3 -c "import json;print(json.load(open('$V/zeiten.json'))['dur'])")
ffmpeg -v error -y -i $S -i $V/sfx.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=mono,loudnorm=I=-15:TP=-1.5,aresample=48000,apad=whole_dur=$D[v];[1:a]volume=0.55[s];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.85[a]" -map "[a]" -c:a aac -b:a 192k -t $D $V/_ton.m4a
fassung(){ # $1 Kanalname, $2 Ausgabe
  HANDLE=$1 python3 engine/render.py $V teil 0 & A=$!; HANDLE=$1 python3 engine/render.py $V teil 1 & B=$!; wait $A; wait $B
  printf "file p0.mp4\nfile p1.mp4\n" > $V/l.txt
  ffmpeg -v error -y -f concat -i $V/l.txt -i $V/_ton.m4a -map 0:v -map 1:a -c copy -t $D -movflags +faststart "$2"
  ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$2"; }
fassung "" "$O"                                          # Instagram und TikTok: @ki.tipps_tricks
fassung "@ki.tippsundtricks" "${O%.mp4}-YouTube.mp4"     # YouTube
rm -f $V/p0.mp4 $V/p1.mp4 $V/l.txt $V/sfx.wav $V/_ton.m4a
