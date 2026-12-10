#!/usr/bin/env python3
"""Tuff edit engine.

Builds a beat-synced 9:16 "tuff / aura" edit (TikTok, Reels, Shorts) from
gameplay clips and a music track, driven by a JSON recipe.

Timeline:
  intro  - one or more shots with their own audio (voice lines), music ducked,
           word-by-word pixel captions
  drop   - white flash, boom, glitch title card
  montage- one shot per N beats: impact shake + zoom punch on every cut,
           fast -> slow -> fast speed ramp, RGB split, motion blur
  end    - hard cut on a beat, no fade, so the video loops

Story edits (60-90 s) use the same timeline with a long intro: narration
voice lines over a music "bed", automatic ducking of the music under speech,
a volume curve for the build-up (and the silence before the drop), black
letterbox shots, fades to black and title cards at any time.

Usage:
  python3 tuff_edit.py recipe.json            # full render
  python3 tuff_edit.py recipe.json --preview  # half resolution, fast
  python3 tuff_edit.py --beats music.mp3      # print detected tempo / drop
"""
import argparse
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SR = 44100
FONT_BOLD = os.path.join(ROOT, "fonts", "Silkscreen-Bold.ttf")
FONT_REG = os.path.join(ROOT, "fonts", "Silkscreen-Regular.ttf")


# --------------------------------------------------------------------------- io
def probe(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate:format=duration",
        "-of", "json", path])
    j = json.loads(out)
    s = j["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den), float(j["format"]["duration"])


def load_audio(path, start=0.0, dur=None, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, start):.3f}"]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-i", path, "-vn"] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    try:
        raw = subprocess.check_output(cmd)
    except subprocess.CalledProcessError:
        raw = b""
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    if dur is not None:
        n = int(round(dur * SR))
        if len(a) < n:
            a = np.vstack([a, np.zeros((n - len(a), 2), np.float32)])
        a = a[:n]
    return a


class FrameReader:
    """Sequential decoder that hands out frames by source time."""

    def __init__(self, path, start, dur, scale_h=None):
        w, h, fps, _ = probe(path)
        if scale_h and scale_h != h:
            w = int(round(w * scale_h / h / 2)) * 2
            h = scale_h
        self.w, self.h, self.fps = w, h, fps
        vf = f"scale={w}:{h}:flags=bicubic"
        self.proc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, start):.3f}", "-t", f"{dur + 0.5:.3f}",
             "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        self.size = w * h * 3
        self.idx = -1
        self.cur = None
        self.prev = None
        self.done = False

    def _read(self):
        if self.done:
            return False
        buf = self.proc.stdout.read(self.size)
        if len(buf) < self.size:
            self.done = True
            return False
        self.prev = self.cur
        self.cur = np.frombuffer(buf, np.uint8).reshape(self.h, self.w, 3)
        self.idx += 1
        return True

    def frames_until(self, t):
        """Advance to the frame at source time t (seconds from start).
        Returns the list of frames passed on the way (for motion blur)."""
        target = int(math.floor(t * self.fps + 1e-6))
        passed = []
        while self.idx < target and self._read():
            passed.append(self.cur)
        if self.cur is None:
            self._read()
            passed.append(self.cur)
        return passed

    def close(self):
        try:
            self.proc.stdout.close()
            self.proc.kill()
            self.proc.wait()
        except Exception:
            pass


# ------------------------------------------------------------------------ beats
def detect_beats(path, offset=0.0, dur=None):
    a = load_audio(path, offset, dur)
    mono = a.mean(axis=1)
    hop, n_fft = 512, 2048
    pad = np.pad(mono, (n_fft // 2, n_fft // 2))
    nfr = 1 + (len(pad) - n_fft) // hop
    win = np.hanning(n_fft).astype(np.float32)
    mags = []
    for s in range(0, nfr, 1024):  # chunked to keep memory low
        e = min(nfr, s + 1024)
        idx = np.arange(n_fft)[None, :] + hop * np.arange(s, e)[:, None]
        mags.append(np.abs(np.fft.rfft(pad[idx] * win, axis=1)).astype(np.float32))
    mag = np.vstack(mags)
    freqs = np.fft.rfftfreq(n_fft, 1.0 / SR)
    logm = np.log1p(10 * mag)
    flux = np.concatenate([[0], np.maximum(0, np.diff(logm, axis=0)).sum(axis=1)])
    low = freqs < 160
    low_energy = mag[:, low].sum(axis=1)
    fps_o = SR / hop

    onset = flux - np.convolve(flux, np.ones(16) / 16, mode="same")
    onset = np.maximum(onset, 0)
    onset /= onset.max() + 1e-9

    # tempo by autocorrelation, weighted around 130 BPM (phonk lives there)
    ac = np.correlate(onset, onset, "full")[len(onset) - 1:]
    lags = np.arange(len(ac), dtype=np.float64)
    lo, hi = int(fps_o * 60 / 180), int(fps_o * 60 / 70)
    cand = lags[lo:hi + 1]
    bpms = 60 * fps_o / cand
    weight = np.exp(-0.5 * (np.log2(bpms / 130.0) / 0.8) ** 2)
    k = int(np.argmax(ac[lo:hi + 1] * weight))
    # refine the period with a parabola around the peak
    p = cand[k]
    if 0 < k < len(cand) - 1:
        y0, y1, y2 = ac[lo + k - 1], ac[lo + k], ac[lo + k + 1]
        den = y0 - 2 * y1 + y2
        if den != 0:
            p = p + 0.5 * (y0 - y2) / den
    period = p
    bpm = 60 * fps_o / period

    # beat phase: the grid offset that lands on the most onset energy
    best, best_phase = -1, 0.0
    for ph in np.linspace(0, period, 96, endpoint=False):
        pos = np.arange(ph, len(onset), period).astype(int)
        sc = onset[pos].sum()
        if sc > best:
            best, best_phase = sc, ph
    beats = np.arange(best_phase, len(onset), period) / fps_o

    # drop: beat where low-end energy jumps the most (after 2 s)
    le = np.convolve(low_energy, np.ones(8) / 8, mode="same")

    def seg_mean(t0, t1):
        i0, i1 = int(max(0, t0) * fps_o), int(max(0, t1) * fps_o)
        return le[i0:max(i0 + 1, i1)].mean()

    spb = 60.0 / bpm
    drop, best_ratio = None, 0
    for b in beats:
        if b < 2.0 or b > beats[-1] - 4 * spb:
            continue
        r = seg_mean(b, b + 4 * spb) / (seg_mean(b - 4 * spb, b) + 1e-6)
        if r > best_ratio:
            best_ratio, drop = r, b
    return {"bpm": float(bpm), "beats": [float(b) for b in beats],
            "drop": float(drop) if drop is not None else float(beats[min(8, len(beats) - 1)]),
            "drop_ratio": float(best_ratio), "duration": len(mono) / SR}


# ---------------------------------------------------------------------- helpers
def rms(x):
    return float(np.sqrt(np.mean(np.square(x))) + 1e-9)


def active_rms(x):
    """RMS of the loud parts only (speech without the pauses)."""
    m = np.abs(x).mean(axis=1) if x.ndim == 2 else np.abs(x)
    if not len(m):
        return 1.0
    win = int(0.05 * SR)
    env = np.convolve(m, np.ones(win) / win, mode="same")
    keep = env > env.max() * 0.15
    return rms(x[keep]) if keep.any() else rms(x)


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ramp_speed(u, fast_in, slow, fast_out):
    a = smooth(u / 0.22)
    b = smooth((u - 0.72) / 0.28)
    s = fast_in * (1 - a) + slow * a
    return s * (1 - b) + fast_out * b


def build_lut(contrast=1.18, lift=-0.035, gamma=1.0):
    x = np.arange(256, dtype=np.float32) / 255.0
    y = 0.5 + (x - 0.5) * contrast           # contrast around mid grey
    y = (y - lift) / (1 - lift) if lift < 0 else y
    y = np.clip(y + lift, 0, 1)                # crush blacks
    y = y ** gamma
    s = y * y * (3 - 2 * y)                    # gentle S-curve
    y = 0.6 * y + 0.4 * s
    return np.clip(y * 255, 0, 255).astype(np.uint8)


def vignette_mask(w, h, strength=0.55):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w / 2) / (w / 2)
    ny = (yy - h / 2) / (h / 2)
    r = np.sqrt(nx * nx * 0.9 + ny * ny * 0.55)
    m = 1 - strength * np.clip((r - 0.45) / 0.75, 0, 1) ** 1.6
    return m[..., None].astype(np.float32)


class TextCache:
    def __init__(self, scale):
        self.scale = scale
        self.cache = {}

    def get(self, text, size, color=(255, 255, 255), stroke=None, bold=True):
        key = (text, size, color, stroke, bold)
        if key in self.cache:
            return self.cache[key]
        size = max(8, int(size * self.scale))
        font = ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)
        st = stroke if stroke is not None else max(2, size // 9)
        bbox = font.getbbox(text, stroke_width=st)
        tw, th = bbox[2] - bbox[0] + 8, bbox[3] - bbox[1] + 8
        img = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.text((4 - bbox[0], 4 - bbox[1]), text, font=font, fill=color + (255,),
               stroke_width=st, stroke_fill=(0, 0, 0, 255))
        arr = np.array(img)
        bgra = arr[..., [2, 1, 0, 3]].copy()
        self.cache[key] = bgra
        return bgra


def blend_rgba(frame, rgba, cx, cy, scale=1.0, alpha=1.0):
    if scale != 1.0:
        rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)
    h, w = rgba.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    fx0, fy0 = max(0, x0), max(0, y0)
    fx1, fy1 = min(frame.shape[1], x0 + w), min(frame.shape[0], y0 + h)
    if fx1 <= fx0 or fy1 <= fy0:
        return
    sub = rgba[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0]
    a = (sub[..., 3:4].astype(np.float32) / 255.0) * alpha
    roi = frame[fy0:fy1, fx0:fx1].astype(np.float32)
    frame[fy0:fy1, fx0:fx1] = (roi * (1 - a) + sub[..., :3].astype(np.float32) * a).astype(np.uint8)


def synth_boom(volume=0.55, seed=3):
    rng = np.random.default_rng(seed)
    n = int(1.2 * SR)
    tt = np.arange(n) / SR
    f = 55 * np.exp(-tt * 2.2) + 32
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.2)
    boom += rng.normal(0, 1, n) * np.exp(-tt * 28) * 0.35
    return (boom * volume).astype(np.float32)


def synth_riser(dur=1.2, volume=1.0, seed=4):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    tt = np.linspace(0, 1, n)
    hp = np.concatenate([[0], np.diff(rng.normal(0, 1, n))])  # bright noise
    return (hp * tt ** 2.5 * 0.08 * volume).astype(np.float32)


def synth_whoosh(dur=0.6, volume=1.0, seed=5):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    tt = np.linspace(0, 1, n)
    noise = rng.normal(0, 1, n)
    lp = np.convolve(noise, np.ones(24) / 24, mode="same")  # darker noise
    env = np.sin(np.pi * tt) ** 2
    return (lp * env * 0.35 * volume).astype(np.float32)


def synth_drone(dur=4.0, volume=1.0, seed=6):
    """Low dark rumble for silences (cold opens)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    tt = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 41 * tt) + 0.6 * np.sin(2 * np.pi * 61.5 * tt + 1.3) + 0.3 * np.sin(2 * np.pi * 82 * tt)
    noise = np.convolve(rng.normal(0, 1, n), np.ones(200) / 200, mode="same") * 6
    env = np.minimum(1, tt / 0.8) * np.minimum(1, (dur - tt) / 0.3)
    return ((tone * 0.5 + noise) * env * 0.05 * volume).astype(np.float32)


def gate(seg, thr_db, depth_db=24.0):
    """Silence the leftovers between words (game noise, wind): below thr_db
    (dBFS, 10 ms windows) the sound drops by depth_db. Opens 30 ms early and
    closes 120 ms late, so no word loses its start or its tail."""
    step = SR // 100
    n = len(seg) // step
    if n < 3:
        return seg
    e = np.sqrt((seg[:n * step] ** 2).reshape(n, step * seg.shape[1]).mean(axis=1))
    loud = 20 * np.log10(e + 1e-9) > thr_db
    o = loud.copy()
    for k in range(1, 4):
        o[:-k] |= loud[k:]
    for k in range(1, 13):
        o[k:] |= loud[:-k]
    g = np.where(o, 1.0, 10 ** (-depth_db / 20))
    g = np.convolve(np.pad(g, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    gs = np.interp(np.arange(len(seg)), np.arange(n) * step + step / 2, g)
    return (seg * gs[:, None]).astype(np.float32)


def add_at(mix, sig, t):
    i0 = int(t * SR)
    if i0 >= len(mix):
        return
    if i0 < 0:
        sig, i0 = sig[-i0:], 0
    n = min(len(sig), len(mix) - i0)
    mix[i0:i0 + n] += sig[:n, None] if sig.ndim == 1 else sig[:n]


def draw_card(fr, R, card, age):
    """Glitch title card: RGB jitter on entry, fade out at the end."""
    W, H = R.W, R.H
    dur = card.get("dur", 1.3)
    ty = card.get("y", 0.70)
    fin = card.get("fade_in", 0.0)
    fade_a = 1.0 if age < dur - 0.2 else max(0.0, (dur - age) / 0.2)
    if fin > 0:
        fade_a *= min(1.0, age / fin)
    size = card.get("size", 150)
    img = R.text.get(card["text"].upper(), size, tuple(card.get("color", [255, 255, 255])))
    glitch = card.get("glitch", True)
    jit = int(10 * R.scale * math.exp(-age * 5)) if glitch else 0
    sc = 1.0 + 0.25 * math.exp(-age * 14) if glitch else 1.0
    if jit:
        red = img.copy(); red[..., :2] = 0
        blu = img.copy(); blu[..., 1:] = 0
        blend_rgba(fr, red, W / 2 + jit, H * ty, sc, 0.7 * fade_a)
        blend_rgba(fr, blu, W / 2 - jit, H * ty, sc, 0.7 * fade_a)
    blend_rgba(fr, img, W / 2, H * ty, sc, fade_a)
    if card.get("sub"):
        sub = R.text.get(card["sub"].upper(), card.get("sub_size", 58), tuple(card.get("sub_color", [200, 160, 255])))
        blend_rgba(fr, sub, W / 2, H * ty + size * 0.75 * R.scale, 1.0, fade_a)


# ----------------------------------------------------------------------- render
MODES = {  # foreground aspect (w/h) inside the 9:16 frame
    "wide": 16 / 9,
    "cine": 2.2,
    "square": 1.0,
    "tall": 4 / 5,
    "full": 9 / 16,
}


class Renderer:
    def __init__(self, recipe, preview=False):
        self.r = recipe
        self.preview = preview
        self.scale = 0.5 if preview else 1.0
        self.W = int(1080 * self.scale) // 2 * 2
        self.H = int(1920 * self.scale) // 2 * 2
        self.fps = recipe.get("fps", 30)
        self.lut = build_lut(recipe.get("contrast", 1.18), recipe.get("lift", -0.035))
        self.vig = vignette_mask(self.W, self.H, recipe.get("vignette", 0.55))
        self.sat = recipe.get("saturation", 1.18)
        self.text = TextCache(self.scale)
        rng = np.random.default_rng(7)
        self.grain = [rng.normal(0, 1, (self.H // 2, self.W // 2, 1)).astype(np.float32) for _ in range(6)]
        self.grain_amt = recipe.get("grain", 5.0)
        self.bg_bright = recipe.get("bg_brightness", 0.45)

    # one source frame -> composed 9:16 frame
    def compose(self, src, mode, focus, zoom, dx, dy, angle, bg_mode="blur"):
        W, H = self.W, self.H
        sh, sw = src.shape[:2]
        aspect = MODES.get(mode, 1.0)
        fw = W
        fh = int(round(W / aspect)) if aspect >= W / H else H
        if aspect < W / H:
            fh = H
            fw = int(round(H * aspect))
        # crop window in source matching the foreground aspect
        if sw / sh > aspect:
            ch = sh
            cw = sh * aspect
        else:
            cw = sw
            ch = sw / aspect
        cx = cw / 2 + (sw - cw) * focus[0]
        cy = ch / 2 + (sh - ch) * focus[1]
        s = fw / cw * zoom
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        A = np.array([[s * ca, -s * sa], [s * sa, s * ca]], np.float32)
        t = np.array([fw / 2 + dx, fh / 2 + dy], np.float32) - A @ np.array([cx, cy], np.float32)
        M = np.hstack([A, t[:, None]])
        fg = cv2.warpAffine(src, M, (fw, fh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if fw == W and fh == H:
            return fg
        if bg_mode == "black":  # cinema letterbox
            bg = np.zeros((H, W, 3), np.uint8)
            y0, x0 = (H - fh) // 2, (W - fw) // 2
            bg[y0:y0 + fh, x0:x0 + fw] = fg
            return bg
        # blurred, darkened cover of the same frame as background
        small = cv2.resize(src, (max(8, sw // 24), max(8, sh // 24)), interpolation=cv2.INTER_AREA)
        bh = H
        bw = int(round(bh * sw / sh))
        bg = cv2.resize(small, (bw, bh), interpolation=cv2.INTER_LINEAR)
        x0 = (bw - W) // 2
        bg = bg[:, x0:x0 + W] if bw >= W else cv2.resize(bg, (W, H))
        bg = cv2.GaussianBlur(bg, (0, 0), 6 * self.scale)
        bg = (bg.astype(np.float32) * self.bg_bright).astype(np.uint8)
        y0 = (H - fh) // 2
        x0 = (W - fw) // 2
        bg[y0:y0 + fh, x0:x0 + fw] = fg
        # thin dark edge around the foreground
        cv2.rectangle(bg, (x0, y0), (x0 + fw - 1, y0 + fh - 1), (0, 0, 0), max(1, int(3 * self.scale)))
        return bg

    def grade(self, frame, n):
        f = cv2.LUT(frame, self.lut)
        if self.sat != 1.0:
            hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[..., 1] = np.clip(hsv[..., 1] * self.sat, 0, 255)
            f = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
        f = f.astype(np.float32) * self.vig
        if self.grain_amt > 0:
            g = cv2.resize(self.grain[n % len(self.grain)], (self.W, self.H), interpolation=cv2.INTER_LINEAR)
            f += g[..., None] * self.grain_amt
        return np.clip(f, 0, 255).astype(np.uint8)

    @staticmethod
    def rgb_split(frame, px):
        px = int(round(px))
        if px <= 0:
            return frame
        out = frame.copy()
        out[:, px:, 2] = frame[:, :-px, 2]   # red right
        out[:, :-px, 0] = frame[:, px:, 0]   # blue left
        return out


def plan(recipe, info):
    """Turn the recipe + beat grid into a list of shots with output times."""
    beats = info["beats"]
    off = recipe.get("music_offset", 0.0)
    drop = recipe.get("drop")
    drop = (drop if isinstance(drop, (int, float)) else info["drop"])
    drop_out = drop - off  # drop time in output seconds
    shots = []
    t = 0.0
    intro = recipe.get("intro", [])
    for i, seg in enumerate(intro):
        d = seg.get("dur")
        if d is None or i == len(intro) - 1:
            d = drop_out - t
        shots.append(dict(seg, kind="intro", t0=t, t1=t + d))
        t += d
    if not intro:
        t = drop_out
    # optional fixed tempo: a grid anchored on the drop, for tracks the detector phases wrong
    if recipe.get("bpm"):
        period = 60.0 / recipe["bpm"]
        beats = [drop + k * period for k in range(0, int((info["duration"] - drop) / period) + 1)]
    # montage on the beat grid (beats in output time)
    grid = [b - off for b in beats if b - off >= drop_out - 1e-3]
    bi = 0
    for seg in recipe["shots"]:
        n = seg.get("beats", recipe.get("beats_per_shot", 2))
        if bi + n >= len(grid):
            break
        shots.append(dict(seg, kind="montage", t0=grid[bi], t1=grid[bi + n]))
        bi += n
    total = shots[-1]["t1"]
    return shots, drop_out, total, grid


def render(recipe_path, preview=False, audio_only=False):
    with open(recipe_path) as fh:
        recipe = json.load(fh)
    base = os.path.dirname(os.path.abspath(recipe_path))

    def P(p):
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))

    music = P(recipe["music"])
    info = detect_beats(music, 0, None)
    shots, drop_out, total, grid = plan(recipe, info)
    print(f"bpm {info['bpm']:.1f}  drop {drop_out:.2f}s  length {total:.2f}s  shots {len(shots)}")

    R = Renderer(recipe, preview)
    W, H, fps = R.W, R.H, R.fps
    nframes = int(round(total * fps))
    out = P(recipe.get("out", "out.mp4"))
    if preview:
        out = out.replace(".mp4", "_preview.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)

    # ---------------- audio
    off = recipe.get("music_offset", 0.0)
    if off >= 0:
        mus = load_audio(music, off, total)
    else:  # music starts -off seconds into the edit
        mus = np.vstack([np.zeros((int(round(-off * SR)), 2), np.float32),
                         load_audio(music, 0.0, max(0.1, total + off))])
        mus = mus[:int(round(total * SR))]
    nd = int(drop_out * SR)
    # loudness: music is levelled by how loud it is after the drop, voices by
    # how loud the speech is, so every edit comes out balanced the same way
    post = mus[nd:nd + int(8 * SR)]
    if len(post):
        mus *= recipe.get("music_level", 0.20) / rms(post)
    env = np.ones(len(mus), np.float32)
    duck = recipe.get("intro_music_volume", 0.35)
    env[:nd] = duck
    fade = int(0.05 * SR)
    env[max(0, nd - fade):nd] = np.linspace(duck, 1, min(fade, nd))
    curve = recipe.get("music_curve")  # [[t, gain], ...] before the drop
    if curve:
        ts = np.arange(nd) / SR
        env[:nd] = np.interp(ts, [p[0] for p in curve], [p[1] for p in curve])
    music_bus = mus * env[:, None] * recipe.get("music_volume", 1.0)
    for b in recipe.get("beds", []):  # extra music under the story: {file, at, offset, dur, level, fade_in, fade_out, lowpass}
        dur = b.get("dur", total - b.get("at", 0.0))
        lp = b.get("lowpass")  # Hz: a muffled, "behind the wall" version of the bed
        seg = load_audio(P(b["file"]), b.get("offset", 0.0), dur, f"lowpass=f={lp},lowpass=f={lp}" if lp else None)
        seg *= b.get("level", 0.08) / rms(seg)
        fi, fo = int(b.get("fade_in", 0.5) * SR), int(b.get("fade_out", 1.0) * SR)
        if fi:
            seg[:fi] *= np.linspace(0, 1, fi)[:, None]
        if fo:
            seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
        add_at(music_bus, seg, b.get("at", 0.0))
    voice_bus = np.zeros_like(music_bus)
    voices = recipe.get("voice", [])
    segs = [load_audio(P(v["clip"]), v["start"], v["dur"]) for v in voices]
    segs = [gate(sg, v["gate"], v.get("gate_depth", 24.0)) if "gate" in v else sg for v, sg in zip(voices, segs)]
    ref = {}
    if recipe.get("voice_norm") == "clip":  # one gain per source: a speaker keeps their own dynamics
        for v, seg in zip(voices, segs):
            ref.setdefault(v["clip"], []).append(seg)
        ref = {k: active_rms(np.vstack(x)) for k, x in ref.items()}
    for v, seg in zip(voices, segs):  # voice lines laid over any shot: {clip, start, dur, at, volume}
        seg *= recipe.get("voice_level", 0.22) * v.get("volume", 1.0) / (ref.get(v["clip"]) or active_rms(seg))
        fi = min(len(seg) // 3, int(v.get("fade_in", 0.06) * SR))
        fo = min(len(seg) // 3, int(v.get("fade_out", 0.15) * SR))
        if fi:
            seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
        if fo:
            seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
        add_at(voice_bus, seg, v["at"])
    depth = recipe.get("duck_under_voice", 0.0)  # 0..1, music dips while someone speaks
    if depth > 0 and voices:
        m = np.abs(voice_bus).mean(axis=1)
        win = int(recipe.get("duck_window", 0.45) * SR)
        e = np.convolve(m, np.ones(win) / win, mode="same")
        e = np.clip(e / (e.max() * 0.25 + 1e-9), 0, 1)
        hold = recipe.get("duck_hold", 0.0)  # stay down through pauses shorter than this
        if hold > 0:
            step = SR // 100
            ed = e[:len(e) // step * step].reshape(-1, step).max(axis=1)
            h = max(1, int(hold * 100))
            ed = np.lib.stride_tricks.sliding_window_view(np.pad(ed, (h // 2, h - h // 2 - 1), mode="edge"), h).max(axis=1)
            e = np.interp(np.arange(len(e)), np.arange(len(ed)) * step + step / 2, ed)
        win2 = int(recipe.get("duck_smooth", 0.35) * SR)  # smooth the gain so it breathes, not pumps
        e = np.convolve(e, np.ones(win2) / win2, mode="same")
        music_bus *= (1 - depth * e)[:, None]
    mix = music_bus + voice_bus
    for s in shots:
        vol = s.get("audio", 1.0 if (s["kind"] == "intro" and not voices) else 0.0)
        if vol <= 0:
            continue
        seg = load_audio(P(s["clip"]), s.get("start", 0.0), s["t1"] - s["t0"])
        seg *= recipe.get("voice_level", 0.22) * vol / active_rms(seg)
        i0 = int(s["t0"] * SR)
        n = min(len(seg), len(mix) - i0)
        mix[i0:i0 + n] += seg[:n]
    # synthesized impact at the drop and a riser into it (no samples needed)
    if recipe.get("boom", True):
        add_at(mix, synth_boom(recipe.get("boom_volume", 0.55)), drop_out)
    if recipe.get("riser", True) and drop_out > 1.0:
        d = min(recipe.get("riser_dur", 1.2), drop_out)
        add_at(mix, synth_riser(d, recipe.get("riser_volume", 1.0)), drop_out - d)
    for fx in recipe.get("sfx", []):  # {type: boom|riser|whoosh, t, volume, dur}
        kind = fx["type"]
        if kind == "drone":
            sig = synth_drone(fx.get("dur", 4.0), fx.get("volume", 1.0))
        elif kind == "boom":
            sig = synth_boom(fx.get("volume", 0.5), seed=int(fx["t"] * 10))
        elif kind == "riser":
            sig = synth_riser(fx.get("dur", 1.2), fx.get("volume", 1.0))
            add_at(mix, sig, fx["t"] - len(sig) / SR)
            continue
        else:
            sig = synth_whoosh(fx.get("dur", 0.6), fx.get("volume", 1.0))
            add_at(mix, sig, fx["t"] - len(sig) / (2 * SR))
            continue
        add_at(mix, sig, fx["t"])
    mix = np.tanh(mix * 1.15)                      # soft limiter
    mix *= 0.89 / (np.abs(mix).max() + 1e-9)
    wav = out.replace(".mp4", "_audio.f32")
    mix.astype(np.float32).tofile(wav)
    if audio_only:  # just the mix, to listen to or measure
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav,
                        out.replace(".mp4", "_mix.wav")], check=True)
        os.remove(wav)
        print("audio:", out.replace(".mp4", "_mix.wav"))
        return

    # ---------------- video
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y",
         "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
         "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav,
         "-c:v", "libx264", "-preset", "veryfast" if preview else "medium",
         "-crf", "23" if preview else str(recipe.get("crf", 19)),
         "-maxrate", "8M" if preview else recipe.get("maxrate", "16M"),
         "-bufsize", "16M" if preview else recipe.get("bufsize", "32M"), "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)

    scale_h = 540 if preview else None
    title = recipe.get("title")
    captions = recipe.get("captions", [])
    wm = recipe.get("watermark")
    flash_beats = set(recipe.get("flash_on_shots", []))
    flashes = recipe.get("flashes", [])  # extra white flashes at output times
    cards = list(recipe.get("cards", []))  # title cards at any time
    if title:
        cards.append(dict(title, t=drop_out))
    frame_i = 0
    for si, s in enumerate(shots):
        d = s["t1"] - s["t0"]
        n0 = int(round(s["t0"] * fps))
        n1 = int(round(s["t1"] * fps))
        mode = s.get("mode", "wide" if s["kind"] == "intro" else recipe.get("mode", "square"))
        focus = s.get("focus", [0.5, 0.5])
        if isinstance(focus, (int, float)):
            focus = [focus, 0.5]
        montage = s["kind"] == "montage"
        ramp = s.get("ramp", montage)
        sp = s.get("speed", 1.0)
        fin, slow, fout = s.get("ramp_curve", recipe.get("ramp_curve", [2.0, 0.6, 1.7]))
        # source time for each output frame of this shot
        src_t = []
        acc = 0.0
        for k in range(n1 - n0):
            src_t.append(acc)
            u = k / max(1, (n1 - n0))
            acc += (ramp_speed(u, fin, slow, fout) if ramp else sp) / fps
        need = acc + 0.1
        black = s.get("black", False)  # a black frame (cold opens, pauses)
        reader = None if black else FrameReader(P(s["clip"]), s.get("start", 0.0), need, scale_h)
        push = s.get("push", 0.06 if montage else 0.04)
        shake_amt = s.get("shake", 26 if montage else 0) * R.scale
        punch = s.get("punch", 0.12 if montage else 0.0)
        split = s.get("split", 14 if montage else 0) * R.scale
        base_zoom = s.get("zoom", 1.0)  # >1 crops in, e.g. to hide a HUD
        bg_mode = s.get("bg", recipe.get("bg", "blur"))
        f_in, f_out = s.get("fade_in", 0.0), s.get("fade_out", 0.0)
        angle_amt = s.get("tilt", 1.4 if montage else 0)
        last = None
        for k in range(n1 - n0):
            tl = k / fps  # time since cut
            passed = reader.frames_until(src_t[k]) if reader else []
            if passed and passed[-1] is not None:
                last = passed[-1]
            if last is None:
                last = np.zeros((reader.h, reader.w, 3) if reader else (H, W, 3), np.uint8)
            src = last
            # motion blur when moving fast through the source
            if len(passed) >= 3:
                src = np.mean(np.stack(passed[-4:]).astype(np.float32), axis=0).astype(np.uint8)
            zoom = base_zoom + push * (k / max(1, n1 - n0)) + punch * math.exp(-tl * 9)
            env_s = math.exp(-tl * 10)
            dx = shake_amt * env_s * math.sin(tl * 70 + si)
            dy = shake_amt * 0.7 * env_s * math.cos(tl * 55 + 2 * si)
            ang = angle_amt * env_s * math.sin(tl * 40 + si)
            if black:
                fr = np.zeros((H, W, 3), np.uint8)
            else:
                fr = R.compose(src, mode, focus, zoom, dx, dy, ang, bg_mode)
                fr = R.grade(fr, frame_i)
            if split > 0:
                fr = R.rgb_split(fr, split * math.exp(-tl * 14))
            t_abs = (n0 + k) / fps
            # white flash at the drop and on chosen shots
            fl = 0.0
            if abs(t_abs - drop_out) < 0.5 and t_abs >= drop_out - 1e-6:
                fl = math.exp(-(t_abs - drop_out) * 9)
            elif si in flash_beats:
                fl = 0.55 * math.exp(-tl * 14)
            for ft in flashes:
                if 0 <= t_abs - ft < 0.5:
                    fl = max(fl, 0.8 * math.exp(-(t_abs - ft) * 10))
            if fl > 0.01:
                fr = (fr.astype(np.float32) * (1 - fl) + 255 * fl).astype(np.uint8)
            # dip to black at shot edges
            dim = 1.0
            if f_in > 0 and tl < f_in:
                dim = min(dim, tl / f_in)
            if f_out > 0 and d - tl < f_out:
                dim = min(dim, max(0.0, (d - tl) / f_out))
            if dim < 1.0:
                fr = (fr.astype(np.float32) * dim).astype(np.uint8)
            # captions (word-by-word pop)
            for c in captions:
                ct, cd = c["t"], c.get("dur", 0.45)
                if ct <= t_abs < ct + cd:
                    age = t_abs - ct
                    style = c.get("style", recipe.get("caption_style", "pop"))
                    if style == "sub":  # calm subtitle: no pop, quick fade in
                        sc, al = 1.0, min(1.0, age / 0.08)
                        size = c.get("size", recipe.get("sub_size", 64))
                    else:
                        sc, al = 1.0 + 0.35 * math.exp(-age * 22), 1.0
                        size = c.get("size", 92)
                    img = R.text.get(c["text"].upper(), size, tuple(c.get("color", [255, 255, 255])))
                    blend_rgba(fr, img, W / 2, H * c.get("y", recipe.get("caption_y", 0.66)), sc, al)
            # title cards (the drop title is one of them)
            for cd_ in cards:
                if cd_["t"] <= t_abs < cd_["t"] + cd_.get("dur", 1.3):
                    draw_card(fr, R, cd_, t_abs - cd_["t"])
            if wm:
                img = R.text.get(wm, 34, (255, 255, 255), bold=False)
                blend_rgba(fr, img, W / 2, H * 0.83, 1.0, 0.45)
            enc.stdin.write(fr.tobytes())
            frame_i += 1
        if reader:
            reader.close()
        print(f"  shot {si + 1}/{len(shots)} {s['kind']:7s} {s['t0']:6.2f}-{s['t1']:6.2f}s  {os.path.basename(s['clip'])}@{s.get('start', 0):.1f}")
    enc.stdin.close()
    enc.wait()
    os.remove(wav)
    print("wrote", out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recipe", nargs="?")
    ap.add_argument("--preview", action="store_true", help="half resolution, faster")
    ap.add_argument("--audio-only", action="store_true", help="write only the audio mix (OUT_mix.wav)")
    ap.add_argument("--beats", metavar="AUDIO", help="print tempo, drop and beat times of a track")
    a = ap.parse_args()
    if a.beats:
        info = detect_beats(a.beats)
        print(f"bpm {info['bpm']:.1f}  drop {info['drop']:.2f}s (x{info['drop_ratio']:.1f})  length {info['duration']:.1f}s")
        print("beats:", " ".join(f"{b:.2f}" for b in info["beats"][:64]))
        return
    if not a.recipe:
        ap.error("recipe required")
    render(a.recipe, a.preview, a.audio_only)


if __name__ == "__main__":
    main()
