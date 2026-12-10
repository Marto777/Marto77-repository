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




sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from words2captions import TOK, parse  # noqa: E402

_env, _words, _gate = {}, {}, {}


def envelope(name, hop=0.01):
    """Speech loudness (dB, 10 ms steps) of a voice stem and where someone is talking."""
    if name not in _env:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", os.path.join(HERE, V, name + ".wav"),
                                       "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
        x = np.frombuffer(raw, np.float32)
        n = int(16000 * hop)
        frames = x[:len(x) // n * n].reshape(-1, n)
        db = 20 * np.log10(np.sqrt((frames ** 2).mean(axis=1)) + 1e-9)
        p97 = float(np.percentile(db, 97))
        db -= p97
        thr = float(np.clip(np.percentile(db, 5) + 9, -34, -22))   # just above this stem's noise floor
        _env[name] = (db, db > thr)
        _gate[name] = round(p97 + thr - 3, 1)   # dBFS: below this it is leftover noise, not speech
    return _env[name]


def words(name):
    """[start, end, word, end_is_known] per word of a transcript."""
    if name not in _words:
        text = open(os.path.join(HERE, "words", name + ".txt")).read()
        known = [m.group(2) is not None for m in TOK.finditer(text)]
        _words[name] = [w + [k] for w, k in zip(parse(text), known)]
    return _words[name]


def quiet_runs(on, i0, i1):
    """Stretches of silence that touch frames i0..i1, as (first, last) frame pairs."""
    runs, k = [], max(0, i0)
    while k <= min(i1, len(on) - 1):
        if not on[k]:
            r0 = k
            while r0 > 0 and not on[r0 - 1]:
                r0 -= 1
            r1 = k
            while r1 < len(on) - 1 and not on[r1 + 1]:
                r1 += 1
            runs.append((r0, r1))
            k = r1 + 1
        else:
            k += 1
    return runs


def cut(name, a, b, lead=0.08, tail=0.25, hop=0.01):
    """Cut points for the sentence whose first and last words start at a and b
    (transcript times). The cuts sit in the silence before and after the
    sentence: nothing of the words around it gets in, nothing of it is lost.
    Returns (start, onset, offset, end): the cut and where the speech begins/ends."""
    db, on = envelope(name, hop)
    W = words(name)
    k0 = min(range(len(W)), key=lambda k: abs(W[k][0] - a))
    k1 = min(range(len(W)), key=lambda k: abs(W[k][0] - b))
    prev = W[k0 - 1] if k0 > 0 else None
    nxt = W[k1 + 1] if k1 + 1 < len(W) else None
    F = lambda t: int(round(t / hop))  # noqa: E731
    # before the sentence: the silence closest to its first word
    lo = F(max(prev[0] + 0.10, a - 0.8)) if prev else 0
    runs = quiet_runs(on, lo, F(a + 0.12))
    good = [r for r in runs if r[1] - r[0] >= 4]
    if good or runs:
        r0, r1 = (good or sorted(runs, key=lambda r: r[1] - r[0]))[-1]
        onset = (r1 + 1) * hop
        start = max(r0 * hop + (0.02 if prev else 0.0), onset - lead)
    else:  # no pause at all: cut at the quietest point
        d = lo + int(np.argmin(db[lo:F(a + 0.12) + 1]))
        start = onset = d * hop
    # after it: the pause after its last word (a word written "start-end" in the
    # transcript is searched from its end, so a long "Yeah?" is not cut short)
    last_end = W[k1][1] if W[k1][3] else b
    lo = F(max(b + 0.12, last_end - 0.15))
    hi = F(min(nxt[0] + 0.45, last_end + 2.0)) if nxt else len(db) - 1
    runs = quiet_runs(on, lo, hi)
    soft = F(nxt[0] + 0.1) if nxt else len(db)
    tiers = ([r for r in runs if r[1] - r[0] >= 8 and r[0] <= soft],   # a real pause before the next word
             [r for r in runs if r[1] - r[0] >= 3 and r[0] <= soft],   # a short one (fast speech)
             [r for r in runs if r[1] - r[0] >= 8])                    # the transcript was early
    pick = next((t[0] if k != 1 else max(t, key=lambda r: r[1] - r[0]) for k, t in enumerate(tiers) if t), None)
    if pick:
        offset = pick[0] * hop
        end = offset + tail if pick[1] >= len(db) - 1 else min(offset + tail, (pick[1] + 1) * hop - 0.02)
    else:
        hi2 = F(nxt[0] + 0.1) if nxt else len(db) - 1
        d = lo + int(np.argmin(db[lo:max(lo + 1, hi2)]))
        offset = end = d * hop
    return round(start, 3), round(onset, 3), round(offset, 3), round(max(end, offset), 3)


voice, captions = [], []
_last = [0.0]  # where the previous sentence ended, in output time


def line(clip, words_file, a, b, at=None, gap=None, **kw):
    """One sentence: words from a to b (transcript start times of its first and
    last word) of a clip's voice stem. It starts speaking at output time `at`,
    or `gap` seconds after the previous sentence ended. Subtitles follow it."""
    name = clip.replace(".mp4", "")
    start, onset, offset, end = cut(name, a, b)
    out_onset = at if at is not None else _last[0] + gap
    shift = out_onset - onset
    voice.append({"clip": V + name + ".wav", "start": start, "dur": round(end - start, 3),
                  "at": round(start + shift, 3),
                  "fade_in": round(min(0.05, max(0.005, onset - start)), 3),
                  "fade_out": round(min(0.15, max(0.01, end - offset)), 3),
                  "gate": _gate[name]})
    # subtitles: the transcript can be ~0.4 s off, so each one waits for the
    # speech to actually start, and the last one leaves soon after the sentence
    db, on = envelope(name)
    cs = caps(words_file, a - 0.01, b + 0.01, a - 0.01 + shift, **kw)
    for k, c in enumerate(cs):
        t0, t1 = c["t"], c["t"] + c["dur"]
        i = int(round((t0 - shift) * 100))
        n = 0
        while 0 <= i < len(on) - 1 and not on[i] and n < 60:
            i, n = i + 1, n + 1
        t0 = out_onset - 0.02 if k == 0 else max(t0 + n * 0.01, out_onset - 0.03)
        if k == len(cs) - 1:
            t1 = min(t1, offset + shift + 0.35)
        c["t"], c["dur"] = round(t0, 2), round(max(0.3, t1 - t0), 2)
    for c0, c1 in zip(cs, cs[1:]):   # never two on screen at once
        c0["dur"] = round(min(c0["dur"], c1["t"] - c0["t"]), 2)
    captions.extend(cs)
    _last[0] = offset + shift


# ---------------------------------------------------------------- dialogue + narration
# cold open
# each line is one whole sentence (first word, last word: transcript start times)
P_ = ",".join(map(str, PURPLE))
line("f_11560.mp4", "f_11560.txt", 28.06, 28.84, at=0.36, size=72)                  # Are you betraying us?
line("f_11560.mp4", "f_11560.txt", 31.60, 32.06, at=2.00, color=RED, size=84)       # I mean... yeah?
# act 1: Flame's narration from one continuous take, a clear pause after every sentence
SENT = 0.55
line("n_000.mp4", "n_000.txt", 0.02, 7.08, at=6.62, emph=["invisible=" + P_])         # Over two years ago ... ever exist.
line("n_000.mp4", "n_000.txt", 8.04, 14.08, gap=SENT, emph=["enderpearl=120,255,200"])  # Thousands of players ... stasis chamber.
line("n_000.mp4", "n_000.txt", 14.72, 17.52, gap=SENT, emph=["invisible=" + P_])       # The Mafia only had one rule, stay invisible.
line("n_000.mp4", "n_000.txt", 18.50, 23.66, gap=SENT,                                 # If anyone broke it ... forever.
     emph=["forever=255,70,70", "void=170,120,255"])
line("n_000.mp4", "n_000.txt", 36.58, 42.78, gap=SENT, emph=["tomb=255,200,90"])      # But then, the Mafia was defeated ... outer end.
line("n_000.mp4", "n_000.txt", 43.26, 46.84, gap=SENT, emph=["conquerors=255,200,90"])  # Today, ... searching for that tomb.
line("n_000.mp4", "n_000.txt", 47.44, 51.26, gap=SENT, emph=["destroy=255,70,70"])    # If they find it ... entire server.
# act 2
line("f_050.mp4", "f_050.txt", 2.02, 5.86, at=48.97, emph=["tomb=255,200,90"])        # As a former high-ranking mafia member, I know where that tomb is.
line("f_11560.mp4", "f_11560.txt", 14.56, 15.58, at=53.83, color=RED, size=72)       # You think I'm here to save you?
line("f_11560.mp4", "f_11560.txt", 16.24, 17.44, gap=SENT, color=RED, size=72)       # How do you think they knew you were coming?
line("f_11560.mp4", "f_11560.txt", 20.40, 22.56, gap=SENT, color=RED, size=72)       # I was the one who told them you guys were coming here.
line("f_12250.mp4", "f_12250.txt", 4.82, 5.72, at=60.86, size=72)                    # You have the power of null?
line("f_12250.mp4", "f_12250.txt", 8.76, 10.86, at=62.76, color=RED, size=80,
     emph=["null=" + P_])                                                            # Yep, the power of null is on my side now, Flame.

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
    "beds": [{"file": "../work/music/requiem.mp3", "at": 0.0, "offset": 10.0, "dur": 4.85,   # cold open: the requiem,
              "level": 0.08, "fade_in": 0.5, "fade_out": 0.35, "lowpass": 900},             # muffled, opens up at the title
             {"file": "../work/music/requiem.mp3", "at": 4.55, "offset": 0.0, "dur": 48.0,
              "level": 0.10, "fade_in": 0.2, "fade_out": 0.8}],   # runs until the phonk takes over
    "duck_under_voice": 0.45,
    "duck_window": 0.5,
    "duck_smooth": 0.35,
    "duck_hold": 1.2,          # the music stays down through the pauses between sentences
    "voice_norm": "clip",      # one level per speaker, not per line
    "voice": voice,
    "voice_level": 0.22,
    "riser_dur": 0.65,
    "boom_volume": 0.6,
    "sfx": [{"type": "riser", "t": 4.55, "dur": 0.7, "volume": 0.8},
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
