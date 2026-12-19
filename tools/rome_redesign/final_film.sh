#!/bin/bash
set -eo pipefail
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
t=tools/rome_redesign
clang "$t/frame.c" $(pkg-config --cflags --libs cairo) -o "$d/frame"
v=prototype/rome10/voices
for num in ${@:-178 186 193 201 207 211 219 226 232 240};do
 music=italy_tension;voice=sigh;start=20100;effect=accent;beat=15500;ending=italy_tension
 case "$num" in
 178) assets=(bg183 bg57 bg185 s333 s167 p390 s399 p389 s337 s276);;
 186) assets=(bg164 bg93 bg190 s340 s167 p396 p395);ending=italy_ceremony;;
 193) assets=(bg41 bg192 bg80 s348 s350 p401 p400 s276 s349 s167 s272);beat=11200;;
 201) assets=(bg42 bg196 bg197 s238 s357 p405 s399 p406 s397);ending=italy_ceremony;;
 207) assets=(bg198 bg76 bg199 s394 s393 p410 s360 s392 s275 p411 s272);;
 211) assets=(bg42 bg201 bg202 s365 s397 s364 p412 p413);beat=20400;;
 219) assets=(bg208 bg207 s370 s397 s371 s398 p418 p419);voice=anger;;
 226) assets=(bg42 bg211 bg212 bg209 s376 s397 s398 p421 p422 s374);beat=11100;;
 232) assets=(bg213 bg215 s380 s382 p425 p426 p427 s398 s381);;
 240) assets=(bg217 bg41 bg47 bg205 bg218 p429 s390 s397 s388 p430 p431 s389);;
 esac
args=()
for a in "${assets[@]}";do
 src=rr_k_$a
 dwebp -quiet "Content/art/$src.webp" -o "$d/$a.png"
 args+=("$d/$a.png")
done
 node "$t/final_film.js" "$d" "$num" "${assets[@]}" | "$d/frame" "${args[@]}" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -i Content/audio/$music.m4a -i "$v/$voice.mp3" -i Content/audio/$effect.m4a -i Content/audio/$ending.m4a -filter_complex "[1:a]volume=.33,atrim=duration=21,afade=t=out:st=17:d=4[a];[2:a]volume=.32,adelay=$start:all=1[b];[3:a]volume=.5,adelay=$beat:all=1[c];[4:a]volume=.32,adelay=20100:all=1,afade=t=out:st=26:d=2.8[g];[a][b][c][g]amix=inputs=4:normalize=0,apad=whole_dur=28.8[m]" -map 0:v -map '[m]' -t 28.8 -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -movflags +faststart -y Content/films/rr_$num.mp4
 ffmpeg -loglevel error -i Content/films/rr_$num.mp4 -vf "select='eq(mod(n,120),83)',scale=230:-1,tile=3x2" -frames:v 1 -y /tmp/crown$num.png
done
