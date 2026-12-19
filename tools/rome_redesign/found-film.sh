#!/bin/bash
set -eo pipefail
dir=tools/rome_redesign
node "$dir/found-art.js"
node "$dir/foundation.js" movie | /tmp/rrframe generated_images/exec-{f32efaec,8478333b,1eb59b76,2ea8143a,55f1a767,05d14f93}*.png | ffmpeg -loglevel error -f rawvideo -pix_fmt bgra -s 1280x720 -r 25 -i - -an -vf scale=960:540 -c:v libx264 -threads 3 -preset fast -crf 21 -pix_fmt yuv420p -y /tmp/rr-found.mp4
v=prototype/rome10/voices
ffmpeg -loglevel error -i /tmp/rr-found.mp4 -i "$v/anger.mp3" -i "$v/laugh.mp3" -i "$v/sad.mp3" -i "$v/sigh.mp3" -i Content/audio/place.m4a -i Content/audio/accent.m4a \
 -filter_complex '[1:a]volume=.5,adelay=7130:all=1[a];[2:a]volume=.7,adelay=14800:all=1[b];[3:a]volume=.54,adelay=22000:all=1[c];[4:a]volume=.4,adelay=12500:all=1[d];[5:a]adelay=11700:all=1[e];[6:a]volume=.8,adelay=20950:all=1[f];[a][b][c][d][e][f]amix=inputs=6:normalize=0,apad=whole_dur=28.8[m]' -map 0:v -map '[m]' -c:v copy -c:a aac -movflags +faststart -y Content/films/rr_2.mp4
