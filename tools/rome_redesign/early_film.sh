#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
v=prototype/rome10/voices
for num in 24 30;do
 if [[ $num = 24 ]];then
  assets=(bg30 bg31 bg32 bg35 s52 s54 s53 p63 p64 p65 p66 p67 p68 p69 p70 p71)
  music=italy_battle;voice=anger;start=10200;effect=accent;beat=17100;ending=italy_ceremony
 else
  assets=(bg38 bg39 bg42 bg44 bg43 bg26 s64 s65 s72 p81 p82 p84 p85 p87 p88 p89)
  music=italy_tension;voice=sigh;start=2600;effect=win;beat=25600;ending=italy_ceremony
 fi
args=()
for a in "${assets[@]}";do
 src=rr_k_$a
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
 node "$t/early_film.js" "$d" "$num" "${assets[@]}" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/$music.m4a -i "$v/$voice.mp3" -i Content/audio/$effect.m4a -i Content/audio/$ending.m4a -filter_complex "[1:a]volume=.33,atrim=duration=21,afade=t=out:st=17:d=4[a];[2:a]volume=.32,adelay=$start:all=1[b];[3:a]volume=.5,adelay=$beat:all=1[c];[4:a]volume=.32,adelay=20100:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][g]amix=inputs=4:normalize=0,apad=whole_dur=28.8[m]" -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_$num.mp4
 ffmpeg -loglevel error -i Content/films/rr_$num.mp4 -vf "select='eq(mod(n,120),83)',scale=230:-1,tile=3x2" -frames:v 1 -y /tmp/crown$num.png
done
