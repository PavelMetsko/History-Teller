#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
args=()
for a in bg2 bg3 bg4 bg5 p3 p4 p5 p6 p7 p8 s9 s1 red mother father; do
 src=rr_k_$a
 case $a in red) src=rr_sab_11;;mother) src=rr_sab_6;;father) src=rr_sab_2;;esac
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
v=prototype/rome10/voices
node "$t/peace.js" "$d" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/italy_tension.m4a -i "$v/anger.mp3" -i Content/audio/accent.m4a -i "$v/sad.mp3" -i "$v/sigh.mp3" -i Content/audio/italy_ceremony.m4a -filter_complex '[1:a]volume=.32,atrim=duration=19,afade=t=out:st=15:d=4[a];[2:a]volume=.35,adelay=5200:all=1[b];[3:a]volume=.7,adelay=7280:all=1[c];[4:a]volume=.4,adelay=12200:all=1[e];[5:a]volume=.5,adelay=18600:all=1[f];[6:a]volume=.34,adelay=18400:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][e][f][g]amix=inputs=6:normalize=0,apad=whole_dur=28.8[m]' -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_6.mp4
