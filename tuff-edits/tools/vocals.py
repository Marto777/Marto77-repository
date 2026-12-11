#!/usr/bin/env python3
"""Speech without the video's music: work/clips/NAME.mp4 -> work/vocals/NAME.wav
(Demucs, htdemucs, two stems). Same as vocals.sh, but also runs on Windows.

    pip install demucs soundfile
    python tools/vocals.py n_000 f_050 f_11560 f_12250
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for name in sys.argv[1:]:
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, name + ".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(ROOT, "work", "clips", name + ".mp4"),
                    "-vn", "-ac", "2", "-ar", "44100", wav], check=True)
    subprocess.run([sys.executable, "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs",
                    "-o", os.path.join(tmp, "out"), wav], check=True, stdout=subprocess.DEVNULL)
    os.makedirs(os.path.join(ROOT, "work", "vocals"), exist_ok=True)
    shutil.copy(os.path.join(tmp, "out", "htdemucs", name, "vocals.wav"), os.path.join(ROOT, "work", "vocals", name + ".wav"))
    shutil.rmtree(tmp, ignore_errors=True)
    print(name, "-> work/vocals/" + name + ".wav")
