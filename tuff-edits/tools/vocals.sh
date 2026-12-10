#!/usr/bin/env bash
# vocals.sh NAME [NAME...] -> work/vocals/NAME.wav
# Separates the speech of work/clips/NAME.mp4 from its background music with
# Demucs (htdemucs, two stems), so voice lines can be cut and laid over our own
# music without the source's soundtrack jumping in and out.
# Needs: pip install demucs soundfile; the model downloads from dl.fbaipublicfiles.com.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
mkdir -p "$here/work/vocals"
for name in "$@"; do
  ffmpeg -v error -y -i "$here/work/clips/$name.mp4" -vn -ac 2 -ar 44100 "$tmp/$name.wav"
  python3 -m demucs --two-stems=vocals -n htdemucs -o "$tmp/out" "$tmp/$name.wav" > /dev/null 2>&1
  cp "$tmp/out/htdemucs/$name/vocals.wav" "$here/work/vocals/$name.wav"
  echo "$name -> work/vocals/$name.wav"
done
rm -rf "$tmp"
