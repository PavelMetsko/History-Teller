#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
v=prototype/rome10/voices
for num in 38 43;do
 if [[ $num = 38 ]];then
  assets=(bg20 bg55 bg26 bg41 s96 s102 s100 s101 p111 p112 p113 p114 p115)
  music=italy_tension;voice=sigh;start=19400;effect=accent;beat=11500;ending=italy_battle
 else
  assets=(bg62 bg60 s110 s114 s113 s124 s112 p126 p127 p128)
  music=italy_tension;voice=anger;start=19400;effect=accent;beat=11700;ending=italy_ceremony
 fi
args=()
for a in "${assets[@]}";do
 src=rr_k_$a
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
 node "$t/civic_film.js" "$d" "$num" "${assets[@]}" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/$music.m4a -i "$v/$voice.mp3" -i Content/audio/$effect.m4a -i Content/audio/$ending.m4a -filter_complex "[1:a]volume=.33,atrim=duration=21,afade=t=out:st=17:d=4[a];[2:a]volume=.32,adelay=$start:all=1[b];[3:a]volume=.5,adelay=$beat:all=1[c];[4:a]volume=.32,adelay=20100:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][g]amix=inputs=4:normalize=0,apad=whole_dur=28.8[m]" -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_$num.mp4
 ffmpeg -loglevel error -i Content/films/rr_$num.mp4 -vf "select='eq(mod(n,120),83)',scale=230:-1,tile=3x2" -frames:v 1 -y /tmp/crown$num.png
done
