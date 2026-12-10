#!/usr/bin/env bash
# fetch.sh NAME URL  -> work/clips/NAME.mp4 + scratch contact sheet (one frame every STEP s)
set -euo pipefail
name="$1"; url="$2"; step="${STEP:-2}"
here="$(cd "$(dirname "$0")/.." && pwd)"
out="$here/work/clips/$name.mp4"
sheet_dir="${SHEETS:-/tmp/claude-0/s/097202170130/scratchpad/sheets}"
mkdir -p "$(dirname "$out")" "$sheet_dir"
curl -sSfL --retry 3 -o "$out" "$url"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")
ffmpeg -v error -y -i "$out" -vf "fps=1/$step,scale=320:-1,drawtext=fontfile=$here/fonts/Silkscreen-Regular.ttf:text='%{pts\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=4x0:padding=2" -frames:v 1 "$sheet_dir/$name.jpg" 2>/dev/null || \
ffmpeg -v error -y -i "$out" -vf "fps=1/$step,scale=320:-1,tile=4x8:padding=2" -frames:v 1 "$sheet_dir/$name.jpg"
echo "$name ${dur}s -> $sheet_dir/$name.jpg"
