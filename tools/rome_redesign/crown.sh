#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
assets=(bg19 bg18 bg20 bg15 bg26 bg7 gate s32 s33 s34 s23 s37 s41 s43 s44 p36 p37 p38 p50 p51 p52 p53)
args=()
for a in "${assets[@]}";do
 src=rr_k_$a
 if [[ $a = gate ]];then src=scene_rr_ref_gate;fi
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
v=prototype/rome10/voices
for num in 15 20;do
 if [[ $num = 15 ]];then
  music=italy_tension;voice=anger;start=15200;effect=accent;beat=16300;ending=italy_battle
 else
  music=italy_battle;voice=sigh;start=17200;effect=win;beat=25600;ending=italy_ceremony
 fi
 node "$t/crown.js" "$d" "$num" "${assets[@]}" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/$music.m4a -i "$v/$voice.mp3" -i Content/audio/$effect.m4a -i Content/audio/$ending.m4a -filter_complex "[1:a]volume=.33,atrim=duration=21,afade=t=out:st=17:d=4[a];[2:a]volume=.32,adelay=$start:all=1[b];[3:a]volume=.5,adelay=$beat:all=1[c];[4:a]volume=.32,adelay=20100:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][g]amix=inputs=4:normalize=0,apad=whole_dur=28.8[m]" -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_$num.mp4
 ffmpeg -loglevel error -i Content/films/rr_$num.mp4 -vf "select='eq(mod(n,120),83)',scale=230:-1,tile=3x2" -frames:v 1 -y /tmp/crown$num.png
done
