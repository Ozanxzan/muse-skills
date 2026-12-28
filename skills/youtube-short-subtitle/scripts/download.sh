#!/usr/bin/env bash
# download.sh <url> <mulai> <akhir> <dir-kerja>  contoh: download.sh https://youtu.be/XXX 1:30 2:25 ~/workspace/short-kerja
set -euo pipefail
URL="$1"; START="$2"; END="$3"; DIR="${4:-$HOME/workspace/short-kerja}"
mkdir -p "$DIR"; cd "$DIR"; rm -f src.*
~/.local/bin/yt-dlp --js-runtimes node \
  -f "bv*[height<=720]+ba/b[height<=720]" \
  --download-sections "*${START}-${END}" \
  --force-keyframes-at-cuts \
  -o "src.%(ext)s" "$URL"
ls -la src.*
