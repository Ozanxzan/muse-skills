#!/usr/bin/env bash
# render.sh <dir-kerja> <out.mp4> — vertikal 9:16, latar blur, subtitle tiktok.ass dibakar.
# Pola persis render Hermes 11 Des 2026.
set -euo pipefail
DIR="$1"; OUT="${2:-$DIR/short.mp4}"
cd "$DIR"
SRC=""
for f in src.mp4 src.webm src.mkv; do
  if [ -f "$f" ]; then SRC="$f"; break; fi
done
test -n "$SRC"; test -f tiktok.ass
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
FADE_START=$(python3 -c "print(max(0, float('$DUR') - 2))")
VF='split=2[bg][fg];[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=42,eq=brightness=-0.12[bgb];[fg]scale=1080:-2[fgs];[bgb][fgs]overlay=(W-w)/2:(H-h)/2,ass=tiktok.ass,format=yuv420p'
AF="loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st=${FADE_START}:d=2"
ffmpeg -hide_banner -loglevel error -y -i "$SRC" -vf "$VF" -af "$AF" \
  -c:v libx264 -preset veryfast -crf 21 -c:a aac -b:a 160k -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 "$OUT"
