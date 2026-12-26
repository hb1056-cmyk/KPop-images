#!/usr/bin/env bash
# Crop a 1024x1024 generation to 16:9 (centre band) and scale to 1920x1080.
#   ./to169.sh out/001.jpg out/001-1080.jpg
set -euo pipefail
in="$1"; out="$2"
mkdir -p "$(dirname "$out")"
ffmpeg -v error -y -i "$in" -vf "crop=iw:iw*9/16:0:(ih-iw*9/16)/2,scale=1920:1080:flags=lanczos" -q:v 2 "$out"
echo "wrote $out"
