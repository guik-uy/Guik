#!/bin/bash
# golpes.sh rNN: acorta los impactos graves (los originales sostienen ~2 s casi al máximo y tapan las voces)
set -e; cd "$(dirname "$0")/../$1/assets/sfx"
for n in 1 2; do ffmpeg -v error -y -i impact-bass-$n.mp3 -af "volume=-3dB,highpass=f=45,afade=t=out:st=0.05:d=0.5:curve=exp,atrim=0:0.56" -ar 48000 -ac 1 golpe-$n.wav; done
