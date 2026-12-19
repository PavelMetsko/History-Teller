#!/bin/bash
set -eo pipefail
film=Content/films/rr_1.mp4
# A low moving water bed recedes as the family enters the hut.
ffmpeg -loglevel error -y -i "$film" -f lavfi -i 'anoisesrc=color=pink:duration=19.2:seed=501' -i prototype/rome10/voices/wow.mp3 -i Content/audio/accent.m4a \
 -filter_complex '[1:a]highpass=f=380,lowpass=f=3900,volume=0.32,tremolo=f=0.45:d=0.6,afade=in:d=0.6,afade=out:st=12:d=2.5[river];[2:a]volume=0.58,adelay=10100:all=1[voice];[3:a]volume=0.36,adelay=16700:all=1[chime];[river][voice][chime]amix=inputs=3:duration=first:normalize=0[m]' \
 -map 0:v -map '[m]' -c:v copy -c:a aac -movflags +faststart "$film.mix.mp4"
mv "$film.mix.mp4" "$film"
