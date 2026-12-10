#!/usr/bin/env python3
"""Builds 03_tomb_story.json: a ~80 s story edit of FlameFrags'
"Protecting the Tomb of the Minecraft Mafia".

  cold open  Mortis admits the betrayal ("Are you betraying us?" / "I mean... yeah?")
  act 1      Flame's narration: the invisible mafia, the one rule, the tomb (requiem bed)
  act 2      tension: "I know where that tomb is", the betrayal, "the power of null"
             (phonk intro builds, silence before the drop)
  act 3      drop: 32-beat war montage, end card
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W2C = os.path.join(HERE, "..", "tools", "words2captions.py")
C = "../work/clips/"
V = "../work/vocals/"   # voice stems (tools/vocals.sh): speech without the video's music
RED = [255, 80, 80]
PURPLE = [200, 130, 255]


def caps(words, t_from, t_to, at, style="sub", y=None, color=None, size=None, emph=(), max_words=3):
    cmd = [sys.executable, W2C, os.path.join(HERE, "words", words), "--from", str(t_from),
           "--to", str(t_to), "--at", str(at), "--style", style, "--max-words", str(max_words)]
    for e in emph:
        cmd += ["--emph", e]
    out = json.loads(subprocess.check_output(cmd))
    for c in out:
        if y is not None:
            c["y"] = y
        if color and "color" not in c:
            c["color"] = color
        if size:
            c["size"] = size
    return out


voice, captions = [], []


_env = {}


def envelope(name, hop=0.01):
    """Speech loudness (dB) of a voice stem, one value per `hop` seconds."""
    if name not in _env:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", os.path.join(HERE, V, name + ".wav"),
                                       "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
        x = np.frombuffer(raw, np.float32)
        n = int(16000 * hop)
        frames = x[:len(x) // n * n].reshape(-1, n)
        db = 20 * np.log10(np.sqrt((frames ** 2).mean(axis=1)) + 1e-9)
        _env[name] = db - np.percentile(db, 97)
    return _env[name]


def snap(name, a, b, lead=0.10, tail=0.18, hop=0.01):
    """Move the cut points of line [a, b] into the silence around its words, so
    no word is clipped: start `lead` s before the first sound, end `tail` s
    after the last, never reaching into the neighbouring words. Where words run
    together, cut at the quietest point instead."""
    db = envelope(name, hop)
    thr = float(np.clip(np.percentile(db, 5) + 9, -34, -22))   # just above this stem's floor
    on = db > thr
    gap = 6                                         # ignore dips < 60 ms inside words
    idx = np.flatnonzero(on)
    if len(idx):
        holes = np.flatnonzero(np.diff(idx) <= gap)
        for h in holes:
            on[idx[h]:idx[h + 1]] = True
    n = len(db)
    i, j = int(round(a / hop)), min(n - 1, int(round(b / hop)))
    # start
    if on[i]:
        lo = i
        while lo > 0 and on[lo - 1] and i - lo < 15:
            lo -= 1
        if lo > 0 and on[lo - 1]:                   # joined to the word before
            w0 = max(0, i - 15)
            start = (w0 + int(np.argmin(db[w0:i + 3]))) * hop
        else:
            start = max(0.0, lo * hop - lead)
    else:
        lo = i
        while lo < j and not on[lo]:
            lo += 1
        prev = i
        while prev > 0 and not on[prev]:
            prev -= 1
        start = max(lo * hop - lead, (prev + 1) * hop + 0.03 if on[prev] else 0.0)
    # end
    if on[j]:
        hi = j
        while hi < n - 1 and on[hi + 1] and hi - j < 50:
            hi += 1
        if hi < n - 1 and on[hi + 1]:               # joined to the word after
            w1 = min(n, j + 51)
            end = (j - 5 + int(np.argmin(db[j - 5:w1]))) * hop
        else:
            nxt = hi + 1
            while nxt < n - 1 and not on[nxt]:
                nxt += 1
            end = min((hi + 1) * hop + tail, nxt * hop - 0.03 if on[nxt] else 1e9)
    else:
        hi = j
        while hi > 0 and not on[hi]:
            hi -= 1
        nxt = j
        while nxt < n - 1 and not on[nxt]:
            nxt += 1
        end = min((hi + 1) * hop + tail, nxt * hop - 0.03 if on[nxt] else 1e9)
    return round(start, 3), round(min(end, n * hop), 3)


def line(clip, words, a, b, at, **kw):
    """Voice line [a, b] of a clip placed at output time `at`, with subtitles.
    The voice is the stem without the video's music, cut in the silences."""
    name = clip.replace(".mp4", "")
    s, e = snap(name, a, b)
    s = max(s, a - at)                              # nothing before 0:00
    voice.append({"clip": V + name + ".wav", "start": s, "dur": round(e - s, 3),
                  "at": round(at - (a - s), 3), "fade_in": 0.05, "fade_out": 0.12})
    captions.extend(caps(words, a, b, at + 0.0, **kw))


# ---------------------------------------------------------------- dialogue + narration
# cold open
line("f_11560.mp4", "f_11560.txt", 28.00, 29.30, 0.30, size=72)                     # Are you betraying us?
line("f_11560.mp4", "f_11560.txt", 31.55, 33.95, 1.95, color=RED, size=84)          # I mean... yeah?
# act 1 narration
# one continuous take of the narration (source 0-53 s), so no line ends on a clip edge
line("n_000.mp4", "n_000.txt", 0.00, 7.50, 6.60, emph=["invisible=" + ",".join(map(str, PURPLE))])
line("n_000.mp4", "n_000.txt", 8.00, 14.50, 14.50, emph=["enderpearl=120,255,200"])
line("n_000.mp4", "n_000.txt", 14.70, 24.05, 21.45,                                   # The Mafia only had one rule...
     emph=["invisible=" + ",".join(map(str, PURPLE)), "forever=255,70,70", "void=170,120,255"])
line("n_000.mp4", "n_000.txt", 36.55, 43.15, 32.00, emph=["tomb=255,200,90"])
line("n_000.mp4", "n_000.txt", 43.24, 51.90, 39.30, emph=["destroy=255,70,70", "conquerors=255,200,90"])
# act 2
line("f_050.mp4", "f_050.txt", 1.95, 6.30, 48.90, emph=["tomb=255,200,90"])
line("f_11560.mp4", "f_11560.txt", 14.48, 15.95, 53.75, color=RED, size=72)          # You think I'm here to save you?
line("f_11560.mp4", "f_11560.txt", 16.18, 17.85, 55.50, color=RED, size=72)          # How do you think they knew...
line("f_11560.mp4", "f_11560.txt", 20.35, 22.95, 57.60, color=RED, size=72)          # I was the one who told them...
line("f_12250.mp4", "f_12250.txt", 4.76, 6.12, 60.80, size=72)              # You have the power of null?
line("f_12250.mp4", "f_12250.txt", 8.70, 11.15, 62.70, color=RED, size=80,
     emph=["null=" + ",".join(map(str, PURPLE))])                                   # Yep, the power of null is on my side now

# captions over the crowded arena shot sit higher
for c in captions:
    if 25.6 <= c["t"] < 28.0:
        c["y"] = 0.33

DROP = 65.85
BEAT = 60 / 125.0


def shot(clip, start, dur=None, **kw):
    s = {"clip": C + clip, "start": start}
    if dur is not None:
        s["dur"] = round(dur, 3)
    s.update(kw)
    return s


T = "tall"
intro = [
    # cold open
    shot("f_015.mp4", 0.0, 1.75, black=True),
    shot("f_11940.mp4", 18.4, 2.80, mode=T, zoom=1.25, focus=[0.55, 0.42], speed=0.45, fade_in=0.15, push=0.10),
    # act 1
    shot("f_000.mp4", 0.0, 4.35, mode=T, speed=0.8, push=0.08),          # 4.55 title over the kingdom
    shot("f_000.mp4", 5.0, 4.10, mode=T, speed=0.7, push=0.08),          # elytra army
    shot("f_000.mp4", 8.1, 1.60, mode=T, speed=0.8, push=0.10),          # throne hall
    shot("f_000.mp4", 10.0, 2.60, mode=T, speed=0.55, push=0.08),        # thousands of players
    shot("f_000.mp4", 11.5, 4.10, mode=T, speed=0.7, push=0.10),         # stasis chambers
    shot("f_015.mp4", 0.0, 4.35, mode=T, speed=0.85, push=0.10),         # purple guard: stay invisible
    shot("f_058.mp4", 2.0, 2.35, mode=T, speed=0.8, zoom=1.12, focus=[0.5, 0.4]),  # if anyone broke it
    shot("f_1518.mp4", 9.2, 3.60, mode=T, speed=0.6, push=0.16),         # into the void
    shot("f_015.mp4", 12.6, 2.70, mode=T, speed=0.8, push=0.08),         # the mafia was defeated
    shot("f_015.mp4", 18.0, 1.50, mode=T, speed=0.8),                    # everything they took
    shot("f_050.mp4", 2.4, 3.30, mode=T, speed=0.6, push=0.12),          # a tomb in the outer end
    shot("f_015.mp4", 28.35, 2.90, mode=T, speed=0.55, focus=[0.5, 0.35]),  # most powerful conquerors
    shot("f_015.mp4", 33.0, 2.90, mode="full", speed=0.8, focus=[0.5, 0.6]),  # searching for that tomb
    shot("f_10980.mp4", 4.0, 3.50, mode=T, speed=0.8, zoom=1.3, focus=[0.55, 0.4]),  # destroy the server
    # act 2
    shot("f_050.mp4", 8.0, 3.10, mode=T, speed=0.6, focus=[0.27, 0.5], fade_in=0.4),  # former mafia member
    shot("f_050.mp4", 6.0, 2.10, mode=T, speed=0.6, push=0.10),          # I know where that tomb is
    shot("f_11940.mp4", 20.0, 1.80, mode=T, zoom=1.15, focus=[0.55, 0.5], speed=0.5),  # you think I'm here to save you?
    shot("f_10980.mp4", 13.0, 1.90, mode=T, zoom=1.25, focus=[0.55, 0.45], speed=0.6),  # they knew you were coming
    shot("f_11940.mp4", 23.3, 3.10, mode=T, zoom=1.2, focus=[0.55, 0.45], speed=0.5),   # I told them
    shot("f_12250.mp4", 4.7, 2.10, mode=T, zoom=1.3, focus=[0.55, 0.45]),               # you have the power of null?
    shot("f_12250.mp4", 8.6, None, mode=T, zoom=1.3, focus=[0.55, 0.45], fade_out=0.55),  # on my side now -> silence
]

montage = [
    shot("f_015.mp4", 9.6, beats=4, mode="full", ramp=False, speed=0.6, push=0.12),
    shot("f_12250.mp4", 9.0, beats=2, mode="full", zoom=1.3, focus=[0.55, 0.45]),
    shot("f_000.mp4", 5.0, beats=2),
    shot("f_10980.mp4", 13.0, beats=2, zoom=1.25, focus=[0.55, 0.45]),
    shot("f_015.mp4", 28.4, beats=2, mode=T, focus=[0.5, 0.35]),
    shot("f_11940.mp4", 21.3, beats=2, mode="full", zoom=1.3, focus=[0.55, 0.42]),
    shot("f_050.mp4", 6.0, beats=2, mode="full"),
    shot("f_10980.mp4", 0.5, beats=2, zoom=1.2, focus=[0.55, 0.4]),
    shot("f_015.mp4", 12.6, beats=2),
    shot("f_11940.mp4", 23.4, beats=2, mode="full", zoom=1.3, focus=[0.55, 0.42]),
    shot("f_000.mp4", 1.5, beats=2),
    shot("f_015.mp4", 33.0, beats=2, mode="full", focus=[0.5, 0.6]),
    shot("f_12250.mp4", 10.4, beats=2, mode="full", zoom=1.3, focus=[0.55, 0.45]),
    shot("f_152.mp4", 8.0, beats=2, zoom=1.25, focus=[0.5, 0.3]),
    shot("f_050.mp4", 8.0, beats=2, mode="full", ramp=False, speed=0.6, focus=[0.27, 0.5]),
]
n_intro = len(intro)
end_t = DROP + 32 * BEAT

recipe = {
    "music": "../work/music/phonk_b.mp3",
    "bpm": 125.0,
    "drop": 13.52,
    "music_offset": round(13.52 - DROP, 3),          # the phonk starts inside act 2
    "music_level": 0.30,
    # the phonk's quiet intro takes over from the requiem and builds until the silence before the drop
    "music_curve": [[0, 0.0], [52.20, 0.0], [52.8, 1.0], [62.0, 1.4], [64.9, 1.6], [65.2, 0.0], [DROP, 0.0]],
    "beds": [{"file": "../work/music/requiem.mp3", "at": 4.55, "offset": 0.0, "dur": 48.0,
              "level": 0.10, "fade_in": 0.2, "fade_out": 0.8}],   # runs until the phonk takes over
    "duck_under_voice": 0.45,
    "duck_window": 0.5,
    "duck_smooth": 0.35,
    "voice": voice,
    "voice_level": 0.22,
    "riser_dur": 0.65,
    "boom_volume": 0.6,
    "sfx": [{"type": "drone", "t": 0.0, "dur": 4.75, "volume": 1.0},       # dark rumble under the cold open
            {"type": "riser", "t": 4.55, "dur": 0.7, "volume": 0.8},
            {"type": "boom", "t": 4.55, "volume": 0.55},
            {"type": "whoosh", "t": 48.4, "volume": 0.6}],
    "flashes": [4.55],
    "caption_y": 0.74,
    "sub_size": 66,
    "captions": captions,
    "cards": [
        {"text": "THE TOMB", "sub": "OF THE MAFIA", "t": 4.55, "dur": 2.4, "y": 0.47, "size": 140, "sub_size": 64},
        {"text": "FLAMEFRAGS", "sub": "PROTECTOR OF THE TOMB", "t": round(end_t - 0.96, 2), "dur": 0.96, "y": 0.70,
         "size": 110, "sub_size": 50, "sub_color": [255, 200, 90]},
    ],
    "title": {"text": "MORTIS", "sub": "JOINED THE NULL", "dur": 1.9, "size": 150, "color": [255, 90, 90]},
    "intro": intro,
    "shots": montage,
    "flash_on_shots": [n_intro + 1, n_intro + 5, n_intro + 9, n_intro + 12],
    "out": "../out/03_tomb_story.mp4",
}

with open(os.path.join(HERE, "03_tomb_story.json"), "w") as fh:
    json.dump(recipe, fh, indent=1)
print("intro shots", n_intro, "captions", len(captions), "voice lines", len(voice),
      "intro length", round(sum(s.get("dur", 0) for s in intro if s.get("dur")), 2), "drop", DROP, "end", round(end_t, 2))
