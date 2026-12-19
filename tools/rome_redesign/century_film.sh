#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
v=prototype/rome10/voices
for num in ${@:-78 82 88 90 96};do
 music=italy_tension;voice=sigh;start=20100;effect=accent;beat=17500;ending=italy_ceremony
 case "$num" in
 78) assets=(bg67 bg101 bg49 s216 s208 s211 s175 p231 p232 p233);;
 82) assets=(bg105 bg41 bg79 s167 s216 s212 p243 p244 p245);voice=anger;beat=22000;ending=italy_tension;;
 88) assets=(bg108 bg92 bg93 s208 s175 s167 s212 s217 p263);beat=15400;voice=anger;;
 90) assets=(bg109 bg98 bg57 bg110 s141 s195 s223 p267 p268 p269);ending=italy_tension;;
 96) assets=(bg114 bg46 bg115 s238 s224 s227 s225 p285 p286 p287 p305);ending=italy_tension;;
 esac
args=()
for a in "${assets[@]}";do
 src=rr_k_$a
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
 node "$t/century_film.js" "$d" "$num" "${assets[@]}" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/$music.m4a -i "$v/$voice.mp3" -i Content/audio/$effect.m4a -i Content/audio/$ending.m4a -filter_complex "[1:a]volume=.33,atrim=duration=21,afade=t=out:st=17:d=4[a];[2:a]volume=.32,adelay=$start:all=1[b];[3:a]volume=.5,adelay=$beat:all=1[c];[4:a]volume=.32,adelay=20100:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][g]amix=inputs=4:normalize=0,apad=whole_dur=28.8[m]" -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_$num.mp4
 ffmpeg -loglevel error -i Content/films/rr_$num.mp4 -vf "select='eq(mod(n,120),83)',scale=230:-1,tile=3x2" -frames:v 1 -y /tmp/crown$num.png
done
