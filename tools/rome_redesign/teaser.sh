#!/bin/bash
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
clang tools/rome_redesign/teaser.c $(pkg-config --cflags --libs cairo libwebp) -o "$tmp/draw"
node - <<'JS' | "$tmp/draw" | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 720x1280 -r 25 -i - -i Content/audio/italy_tension.m4a -i prototype/rome10/voices/laugh.mp3 -i Content/audio/place.m4a -i Content/audio/accent.m4a -filter_complex '[1:a]volume=.5,atrim=duration=14,afade=out:st=13:d=1[m];[2:a]adelay=350:all=1,volume=.6[l];[3:a]adelay=6210:all=1[p];[4:a]adelay=8710:all=1[a];[m][l][p][a]amix=inputs=4:duration=first:normalize=0[s]' -map 0:v -map '[s]' -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart -y dist/HistoryTeller-Remus-RU.mp4
const clips=require('./Content/films/rr_2.json')
for(let f=0;f<350;f++){
 const alt=f>=175
 const clip=alt?clips.rr_found_welcome:clips.rr_found_legend
 const i=alt?Math.min(clip.length-1,Math.floor((f-175)*.69)):Math.min(clip.length-1,Math.floor(f*1.16))
 const sprites=clip[i][0]
 console.log(f,sprites.length,...sprites.flat())
}
JS
