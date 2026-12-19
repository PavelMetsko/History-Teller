#!/bin/bash
set -eo pipefail
dir=tools/rome_redesign
clang "$dir/frame.c" $(pkg-config --cflags --libs cairo) -o /tmp/rrframe
frames(){ node "$dir/render.js" "$1" | /tmp/rrframe generated_images/exec-{147fec68,62f3ff,1361f,058ba,dddfca,fdb36,39f70a84,e7717181,a90ce8e3,b4dae28f,0562ef56,3ad89588,05d14f93,a7d56b9a}*.png; }
if [[ "$*" == 1 ]]; then bash "$dir/found-film.sh"; exit; fi
if [[ "$*" != 0 ]]; then
frames art | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -i - -y /tmp/rr%02d.png
python3 "$dir/art.py"
else
python3 "$dir/tiber.py"
fi
if [[ $# -eq 0 ]]; then set -- {0..9}; fi
for i in "$@"; do
if [[ "$i" == 1 ]]; then bash "$dir/found-film.sh"; continue; fi
frames "$i" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -an -vf scale=960:540 -c:v libx264 -threads 3 -preset veryfast -crf 21 -pix_fmt yuv420p -movflags +faststart -y "Content/films/rr_$((i+1)).mp4"
if [[ "$i" == 0 ]]; then bash "$dir/tiber-audio.sh"; fi
done
