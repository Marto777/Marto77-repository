#!/usr/bin/env python3
"""Download the source clips listed in tools/sources.tsv into work/clips/,
for free with yt-dlp (no vidIQ credits). Works on Windows, macOS and Linux.

    pip install yt-dlp          (and have ffmpeg on PATH)
    python tools/fetch_sources.py            # every clip that is missing
    python tools/fetch_sources.py n_000 f_050  # just these

Clips are 1080p (60 fps when the video has it), cut at the exact seconds.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIPS = os.path.join(ROOT, "work", "clips")


def rows():
    for line in open(os.path.join(ROOT, "tools", "sources.tsv"), encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            name, vid, a, b = line.rstrip("\n").split("\t")[:4]
            yield name, vid, float(a), float(b)


def main(only):
    os.makedirs(CLIPS, exist_ok=True)
    for name, vid, a, b in rows():
        if only and name not in only:
            continue
        out = os.path.join(CLIPS, name + ".mp4")
        if os.path.exists(out) and not only:
            continue
        print(f"{name}: {vid} {a:g}-{b:g} s")
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings",
                        "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b[height<=1080]",
                        "--download-sections", f"*{a}-{b}", "--force-keyframes-at-cuts",
                        "--merge-output-format", "mp4", "-o", out,
                        f"https://www.youtube.com/watch?v={vid}"], check=True)


if __name__ == "__main__":
    main(set(sys.argv[1:]))
