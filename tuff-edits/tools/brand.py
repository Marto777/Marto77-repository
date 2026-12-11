#!/usr/bin/env python3
"""Channel art for SMP Cinema: profile picture, banner and video watermark.

    python3 tools/brand.py [OUT_DIR]      (default: branding/)

Everything is drawn here, nothing is downloaded: the mascot is an original
Minecraft-style head (hood, mask, glowing eyes), rendered in 3D from 8x8
"skin" faces like a real Minecraft head.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_BOLD = os.path.join(ROOT, "fonts", "Silkscreen-Bold.ttf")
FONT_REG = os.path.join(ROOT, "fonts", "Silkscreen-Regular.ttf")

AURA = (176, 92, 255)       # the channel colour: purple "aura"
GOLD = (255, 200, 90)

# ---------------------------------------------------------------- the mascot's skin (8x8 per face)
PAL = {
    "H": (38, 28, 54), "h": (56, 41, 78), "d": (24, 18, 35),          # hood
    "S": (92, 64, 48), "s": (122, 86, 62),                            # skin
    "M": (20, 16, 27), "m": (48, 37, 64),                             # mask
    "E": None, "e": None,                                             # eyes: glow, core
}
FRONT = ["HHHhHHHH",
         "HHddddHH",
         "HdSSSSdH",
         "HEeSSeEH",
         "HSSsSSSH",
         "HMMMMMMH",
         "HMmMMmMH",
         "HMMMMMMH"]
SIDE = ["HHhHHHHH",      # col 0 touches the front face
        "HHHHhHHH",
        "dHHHHHhH",
        "dHHHHHHH",
        "dHHHHhHH",
        "MHHHHHHH",
        "MHhHHHHH",
        "MMHHHHHH"]
TOP = ["HHHHHHHH",       # row 7 touches the front face
       "HhHHHHhH",
       "HHHdHHHH",
       "HHdhdHHH",
       "HHHdHHhH",
       "HhHHHHHH",
       "HHHHhHHH",
       "HHHHHHHH"]


def color(ch, aura):
    if ch == "E":
        return aura
    if ch == "e":
        return tuple(int(c + (255 - c) * 0.65) for c in aura)
    return PAL[ch]


def project(p, yaw=-34, pitch=21):
    x, y, z = p[0] - 4, p[1] - 4, p[2] - 4
    a, b = math.radians(yaw), math.radians(pitch)
    x1, z1 = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    y2 = y * math.cos(b) - z1 * math.sin(b)
    return x1, -y2


def head(size, aura=AURA, seed=3, glow=True):
    """RGBA image, size x size, of the head with its glow."""
    ss = 4
    S = size * ss
    rng = np.random.default_rng(seed)
    scale = S * 0.068
    cx, cy = S / 2, S / 2 + S * 0.02
    quads = []   # (points, rgb, emissive)

    def add(face, rows, corner):
        shade = {"front": 1.0, "side": 0.66, "top": 1.2}[face]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                pts = [project(corner(i + di, j + dj)) for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1))]
                pts = [(cx + px * scale, cy + py * scale) for px, py in pts]
                c = color(ch, aura)
                emissive = ch in "Ee"
                if not emissive:
                    k = shade * rng.uniform(0.9, 1.1)
                    c = tuple(int(min(255, v * k)) for v in c)
                quads.append((pts, c, emissive))

    add("front", FRONT, lambda u, v: (u, 8 - v, 8))
    add("side", SIDE, lambda u, v: (8, 8 - v, 8 - u))
    add("top", TOP, lambda u, v: (u, 8, v))

    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for pts, c, _ in quads:
        d.polygon(pts, fill=c + (255,), outline=c + (255,))
    # thin dark edges between the pixels, like a real skin up close
    for pts, c, em in quads:
        if not em:
            d.line(pts + [pts[0]], fill=tuple(int(v * 0.8) for v in c) + (255,), width=max(1, S // 900))
    if not glow:
        return img.resize((size, size), Image.LANCZOS)

    alpha = img.split()[3]
    # aura around the silhouette
    halo = Image.new("RGBA", (S, S), aura + (0,))
    halo.putalpha(alpha.filter(ImageFilter.GaussianBlur(S * 0.035)).point(lambda a: int(a * 0.85)))
    # bloom from the eyes
    eyes = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    de = ImageDraw.Draw(eyes)
    for pts, c, em in quads:
        if em:
            de.polygon(pts, fill=aura + (255,))
    bloom = eyes.filter(ImageFilter.GaussianBlur(S * 0.03))
    bloom2 = eyes.filter(ImageFilter.GaussianBlur(S * 0.008))
    out = Image.alpha_composite(halo, img)
    out = Image.alpha_composite(out, bloom)
    out = Image.alpha_composite(out, bloom2)
    return out.resize((size, size), Image.LANCZOS)


# ---------------------------------------------------------------- backgrounds
def radial(w, h, cx, cy, inner, outer, radius):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.clip(np.hypot(xx - cx, yy - cy) / radius, 0, 1) ** 1.3
    a = np.array(inner, np.float32)[None, None]
    b = np.array(outer, np.float32)[None, None]
    return a + (b - a) * r[..., None]


def particles(img, n, box, aura, seed, size=(6, 18)):
    """Square Minecraft-style particles drifting upward, brighter near the bottom."""
    rng = np.random.default_rng(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        s = rng.uniform(*size)
        k = rng.uniform(0.5, 1.15)
        c = tuple(int(min(255, v * k)) for v in aura)
        a = int(rng.uniform(40, 200) * (0.4 + 0.6 * (y - y0) / max(1, y1 - y0)))
        d.rectangle([x, y, x + s, y + s], fill=c + (a,))
    glow = layer.filter(ImageFilter.GaussianBlur(size[1] * 0.6))
    img.alpha_composite(glow)
    img.alpha_composite(layer)


def skyline(w, h, base_y, block, rough, color, seed, castle=None):
    """A blocky silhouette: terrain from a random walk on a block grid, plus towers."""
    rng = np.random.default_rng(seed)
    cols = w // block + 2
    hts = np.zeros(cols)
    v = 0.0
    for i in range(cols):
        v = np.clip(v + rng.integers(-1, 2) * rough, -3, 4)
        hts[i] = v
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i in range(cols):
        top = base_y - hts[i] * block
        d.rectangle([i * block, top, (i + 1) * block, h], fill=color)
    if castle:  # (x_center, width_blocks, height_blocks)
        xc, wb, hb = castle
        x0 = xc - wb * block / 2
        d.rectangle([x0, base_y - hb * block, x0 + wb * block, h], fill=color)
        for k in range(0, wb, 2):  # battlements
            d.rectangle([x0 + k * block, base_y - (hb + 1) * block, x0 + (k + 1) * block, h], fill=color)
        for tx in (x0 - block, x0 + wb * block - 2 * block):  # towers
            d.rectangle([tx, base_y - (hb + 4) * block, tx + 3 * block, h], fill=color)
            for k in range(0, 3, 2):
                d.rectangle([tx + k * block, base_y - (hb + 5) * block, tx + (k + 1) * block, h], fill=color)
    return layer


def glow_text(img, xy, text, font, fill, glow, blur, split=0):
    """Text with a soft glow and an optional RGB split, like the edits' titles."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text(xy, text, font=font, fill=glow + (255,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))
    if split:
        for off, ch in ((-split, (255, 40, 90)), (split, (40, 200, 255))):
            l2 = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(l2).text((xy[0] + off, xy[1]), text, font=font, fill=ch + (120,))
            img.alpha_composite(l2)
    ImageDraw.Draw(img).text(xy, text, font=font, fill=fill + (255,))


# ---------------------------------------------------------------- the three pieces
def avatar(size=800, aura=AURA, seed=3):
    bg = radial(size, size, size * 0.5, size * 0.42, (70, 30, 112), (7, 5, 13), size * 0.62)
    img = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
    # a soft spotlight from above: the "cinema" light
    spot = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(spot).polygon([(size * 0.42, -10), (size * 0.58, -10), (size * 0.86, size), (size * 0.14, size)],
                                 fill=GOLD + (34,))
    img.alpha_composite(spot.filter(ImageFilter.GaussianBlur(size * 0.05)))
    particles(img, 70, (0, size * 0.15, size, size), aura, seed, (size / 130, size / 55))
    h = head(int(size * 0.80), aura, seed)
    img.alpha_composite(h, (int(size * 0.10), int(size * 0.10)))
    # vignette
    v = radial(size, size, size / 2, size / 2, (255, 255, 255), (120, 120, 120), size * 0.75)
    img = ImageChops.multiply(img.convert("RGB"), Image.fromarray(v.astype(np.uint8)))
    return img


def banner(aura=AURA, seed=3):
    W, H = 2560, 1440
    bg = radial(W, H, W / 2, H * 0.52, (46, 22, 78), (5, 4, 10), W * 0.55)
    img = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
    # glow behind the castle, then three silhouette layers (far to near)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([W / 2 - 700, H * 0.42, W / 2 + 700, H * 1.05], fill=aura + (70,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(160)))
    img.alpha_composite(skyline(W, H, 930, 24, 1, (30, 19, 47, 255), seed + 1, castle=(W * 0.5, 22, 9)))
    img.alpha_composite(skyline(W, H, 1000, 40, 1, (18, 12, 29, 255), seed + 2))
    img.alpha_composite(skyline(W, H, 1080, 64, 1, (9, 6, 15, 255), seed + 3))
    particles(img, 260, (0, 300, W, 1200), aura, seed, (6, 18))
    # the safe area every device shows is 1546 x 423 in the middle (507..2053, 508..931)
    sx0, sx1, sy0, sy1 = 507, 2053, 508, 931
    hs = 360
    h = head(hs, aura, seed)
    title_b = ImageFont.truetype(FONT_BOLD, 132)
    tag_f = ImageFont.truetype(FONT_REG, 42)
    t1, t2 = "SMP ", "CINEMA"
    w1 = title_b.getlength(t1)
    w2 = title_b.getlength(t2)
    tag = "EVERY SMP. EVERY WAR. EVERY STORY."
    wt = tag_f.getlength(tag)
    block_w = hs * 0.78 + 30 + max(w1 + w2, wt)
    x = (sx0 + sx1) / 2 - block_w / 2
    cy = (sy0 + sy1) / 2
    img.alpha_composite(h, (int(x - hs * 0.11), int(cy - hs / 2 - 6)))
    tx = x + hs * 0.78 + 30
    ty = cy - 104
    glow_text(img, (tx, ty), t1, title_b, aura, aura, 16, split=4)
    glow_text(img, (tx + w1, ty), t2, title_b, (255, 255, 255), aura, 16, split=4)
    glow_text(img, (tx + 4, ty + 160), tag, tag_f, (225, 215, 240), (0, 0, 0), 6)
    # thin film-strip lines above and below the title, inside the safe area
    d = ImageDraw.Draw(img)
    strip = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(strip)
    for yy in (sy0 + 16, sy1 - 28):
        for k in range(int(sx0 + 40), int(sx1 - 40), 44):
            ds.rounded_rectangle([k, yy, k + 20, yy + 12], radius=3, fill=(255, 255, 255, 30))
    img.alpha_composite(strip)
    d = ImageDraw.Draw(img)
    return img.convert("RGB")


def watermark(size=150, aura=AURA, seed=3):
    return head(size, aura, seed)


def preview_banner(b, path):
    """How the banner shows on TV (all), desktop (2560x423) and phone (1546x423)."""
    small = b.resize((1280, 720), Image.LANCZOS).convert("RGB")
    d = ImageDraw.Draw(small)
    d.rectangle([0, 254, 1279, 465], outline=(255, 210, 0), width=3)          # desktop
    d.rectangle([253, 254, 1026, 465], outline=(0, 230, 255), width=3)        # phone / safe area
    small.save(path)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "branding")
    os.makedirs(out, exist_ok=True)
    av = avatar(800)
    av.save(os.path.join(out, "profile_800.png"))
    b = banner()
    b.save(os.path.join(out, "banner_2560x1440.png"))
    b.crop((0, 508, 2560, 931)).save(os.path.join(out, "_banner_desktop_view.png"))
    preview_banner(b, os.path.join(out, "_banner_safe_areas.png"))
    watermark(150).save(os.path.join(out, "watermark_150.png"))
    print("wrote", out)
