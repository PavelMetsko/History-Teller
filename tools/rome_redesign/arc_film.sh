#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
v=prototype/rome10/voices
for num in ${@:-103 109 112 118 123 128};do
 music=italy_tension;voice=sigh;start=20100;effect=accent;beat=17500;ending=italy_ceremony
 case "$num" in
 103) assets=(bg117 bg92 bg50 s240 s241 s243 s275 p308 p309);ending=italy_tension;;
 109) assets=(bg41 bg42 bg120 s243 s275 p314 p315 s167 s242);voice=anger;ending=italy_tension;;
 112) assets=(bg125 bg123 bg124 s167 s252 s251 s253 p318 s279 p319 p320);voice=anger;beat=24200;;
 118) assets=(bg129 bg107 bg50 bg66 p326 s256 s261 p327 s282);ending=italy_tension;;
 123) assets=(bg57 bg133 bg93 s265 s256 p332 s261 p333);beat=21200;;
 128) assets=(bg137 bg138 s266 s267 s284 p338 s268 s256 p340);beat=24100;start=15900;;
 esac
args=()
for a in "${assets[@]}";do
 src=rr_k_$a
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
 node "$t/arc_film.js" "$d" "$num" "${assets[@]}" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/$music.m4a -i "$v/$voice.mp3" -i Content/audio/$effect.m4a -i Content/audio/$ending.m4a -filter_complex "[1:a]volume=.33,atrim=duration=21,afade=t=out:st=17:d=4[a];[2:a]volume=.32,adelay=$start:all=1[b];[3:a]volume=.5,adelay=$beat:all=1[c];[4:a]volume=.32,adelay=20100:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][g]amix=inputs=4:normalize=0,apad=whole_dur=28.8[m]" -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_$num.mp4
 ffmpeg -loglevel error -i Content/films/rr_$num.mp4 -vf "select='eq(mod(n,120),83)',scale=230:-1,tile=3x2" -frames:v 1 -y /tmp/crown$num.png
done
