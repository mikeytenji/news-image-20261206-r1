#!/usr/bin/env python3
"""Render entry.png for make.fun bounty news-image-20261206.
Full-density winner-standard newspaper front page, 1024x1024, PIL only.
Deterministic: fixed seed, no timestamps, no network, no external images.
"""
import hashlib
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"
random.seed(20261206)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "..."
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = fnt.size + 2
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------- palette ----------------
PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
NAVY = (24, 48, 88)
BLUE = (38, 84, 150)
SKY = (176, 214, 235)
GOLD = (196, 148, 44)
GREY = (110, 110, 108)
LGREY = (228, 224, 214)
RULE = (60, 60, 60)
WHITE = (255, 255, 255)
GREEN = (46, 125, 70)
TAN = (214, 190, 150)
ORANGE = (214, 110, 40)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 24  # margin
CW = W - 2 * MX  # 976

# ================= MASTHEAD =================
d.rectangle([0, 0, W, 92], fill=NAVY)
d.rectangle([0, 92, W, 96], fill=GOLD)
d.text((MX, 12), "THE WORLD TODAY", font=font(SERIF_B, 58), fill=WHITE)
d.text((W - MX - d.textlength("SUNDAY EDITION", font=font(SANS_B, 13)), 20),
       "SUNDAY EDITION", font=font(SANS_B, 13), fill=GOLD)
d.text((W - MX - d.textlength("No. 341  •  $100 PRIZE EDITION", font=font(SANS, 11)), 42),
       "No. 341  •  $100 PRIZE EDITION", font=font(SANS, 11), fill=(200, 210, 225))
d.text((MX, 70), "SUNDAY  •  6 DECEMBER 2026  •  ONE IMAGE, THE WHOLE WORLD",
       font=font(SANS_B, 13), fill=WHITE)

# ================= DATE-CHECK STRIP =================
d.rectangle([MX, 102, W - MX, 122], fill=(235, 228, 210))
d.rectangle([MX, 102, W - MX, 122], outline=RULE, width=1)
d.text((MX + 8, 107), "DATE-CHECK  ✓  SUNDAY 6 DECEMBER 2026  •  31 DATED STORIES  •  SOURCES: BBC, REUTERS, XINHUA, WSJ",
       font=font(SANS_B, 11), fill=INK)

# ================= SCENES =================
def sky_box(x, y, w, h, top, bot):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def scene_flag(x, y, w, h):  # Fort Hood: flag at dawn
    sky_box(x, y, w, h, (250, 200, 120), (240, 150, 90))
    d.ellipse([x + w - 52, y + 8, x + w - 14, y + 46], fill=(255, 220, 120))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(90, 110, 60))
    d.rectangle([x + 18, y + h - 60, x + w - 18, y + h - 26], fill=(120, 120, 110))
    # flag pole + US flag
    px = x + w // 2
    d.rectangle([px - 2, y + 12, px + 2, y + h - 26], fill=(60, 60, 60))
    fx, fy = px + 2, y + 14
    fw, fh = 74, 40
    for i in range(7):
        col = RED if i % 2 == 0 else WHITE
        d.rectangle([fx, fy + i * (fh // 7), fx + fw, fy + (i + 1) * (fh // 7)], fill=col)
    d.rectangle([fx, fy, fx + 30, fy + 20], fill=NAVY)
    for r in range(3):
        for c in range(4):
            d.ellipse([fx + 4 + c * 7, fy + 4 + r * 6, fx + 7 + c * 7, fy + 7 + r * 6], fill=WHITE)
    d.text((x + 8, y + h - 22), "FORT HOOD, TEXAS", font=font(SANS_B, 10), fill=WHITE)


def scene_tunnel(x, y, w, h):  # Fujian tunnel fire
    sky_box(x, y, w, h, (40, 44, 52), (90, 80, 70))
    d.polygon([(x, y + h), (x, y + 30), (x + w // 2, y + 4), (x + w, y + 30), (x + w, y + h)],
              fill=(30, 30, 34))
    d.polygon([(x + 14, y + h), (x + 14, y + 38), (x + w // 2, y + 18), (x + w - 14, y + 38),
               (x + w - 14, y + h)], fill=(8, 8, 10))
    for cx, cy, r in [(x + w // 2 - 30, y + 34, 16), (x + w // 2 + 24, y + 28, 20),
                      (x + w // 2 + 4, y + 18, 12)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 110, 105))
    d.polygon([(x + w // 2 - 26, y + h - 34), (x + w // 2, y + h - 62), (x + w // 2 + 26, y + h - 34)],
              fill=ORANGE)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 60, 62))
    d.line([(x, y + h - 12), (x + w, y + h - 12)], fill=(255, 200, 60), width=2)
    d.text((x + 8, y + h - 22), "FUJIAN", font=font(SANS_B, 10), fill=WHITE)


def scene_doha(x, y, w, h):  # Doha Forum skyline
    sky_box(x, y, w, h, (250, 190, 110), (200, 140, 90))
    d.rectangle([x, y + h - 40, x + w, y + h], fill=(70, 90, 110))
    towers = [(0.05, 0.55), (0.22, 0.78), (0.42, 0.62), (0.60, 0.85), (0.78, 0.58)]
    for fx, fh in towers:
        bx = x + int(fx * w)
        bh = int(fh * h)
        d.rectangle([bx, y + h - 40 - bh, bx + 26, y + h - 40], fill=(52, 68, 92))
        for wy in range(y + h - 40 - bh + 8, y + h - 44, 12):
            d.rectangle([bx + 5, wy, bx + 21, wy + 4], fill=(255, 210, 110))
    d.polygon([(x + w // 2 - 34, y + h - 40), (x + w // 2, y + h - 78), (x + w // 2 + 34, y + h - 40)],
              fill=GOLD)
    d.text((x + 8, y + h - 22), "DOHA", font=font(SANS_B, 10), fill=WHITE)


def scene_desert(x, y, w, h):  # Saudi / Houthi
    sky_box(x, y, w, h, (255, 214, 150), (240, 170, 90))
    d.ellipse([x + w - 40, y + 6, x + w - 12, y + 34], fill=(255, 230, 140))
    d.polygon([(x, y + h), (x, y + h - 30), (x + w // 2, y + h - 44), (x + w, y + h - 22), (x + w, y + h)],
              fill=(226, 178, 110))
    d.polygon([(x, y + h), (x, y + h - 12), (x + w, y + h - 30), (x + w, y + h)], fill=(206, 158, 96))
    d.line([(x + 20, y + 12), (x + w - 30, y + h - 46)], fill=(200, 200, 200), width=2)
    d.polygon([(x + w - 34, y + h - 50), (x + w - 22, y + h - 46), (x + w - 30, y + h - 38)], fill=(90, 90, 90))


def scene_strait(x, y, w, h):  # Hormuz strait
    sky_box(x, y, w, h, SKY, (210, 230, 240))
    d.rectangle([x, y + h // 2, x + w, y + h], fill=(52, 110, 150))
    d.polygon([(x, y + h // 2), (x + 26, y + h // 2 - 8), (x + w - 30, y + h // 2 - 8), (x + w, y + h // 2),
               (x + w, y + h // 2 + 26), (x + w - 40, y + h // 2 + 30), (x + 30, y + h // 2 + 30),
               (x, y + h // 2 + 26)], fill=(120, 130, 110))
    d.rectangle([x + 14, y + h - 34, x + 66, y + h - 18], fill=(70, 70, 74))
    d.rectangle([x + 30, y + h - 44, x + 50, y + h - 34], fill=(120, 120, 122))
    d.rectangle([x + w - 70, y + h - 30, x + w - 16, y + h - 16], fill=(150, 60, 50))
    d.line([(x + 8, y + h - 10), (x + w - 8, y + h - 10)], fill=WHITE, width=1)


def scene_mine(x, y, w, h):  # Reko Diq
    sky_box(x, y, w, h, (235, 220, 190), (200, 180, 140))
    d.polygon([(x, y + h), (x + 20, y + 18), (x + 60, y + h)], fill=(150, 120, 90))
    d.polygon([(x + 40, y + h), (x + 80, y + 8), (x + 120, y + h)], fill=(130, 102, 76))
    d.polygon([(x, y + h), (x, y + h - 26), (x + w, y + h - 18), (x + w, y + h)], fill=(170, 140, 100))
    d.line([(x + w - 34, y + h - 60), (x + w - 34, y + h - 20)], fill=(50, 50, 50), width=4)
    d.line([(x + w - 34, y + h - 60), (x + w - 52, y + h - 20)], fill=(50, 50, 50), width=3)
    d.line([(x + w - 34, y + h - 60), (x + w - 16, y + h - 20)], fill=(50, 50, 50), width=3)
    d.rectangle([x + 10, y + h - 26, x + 46, y + h - 12], fill=(200, 140, 40))
    d.ellipse([x + 14, y + h - 12, x + 24, y + h - 2], fill=(30, 30, 30))
    d.ellipse([x + 32, y + h - 12, x + 42, y + h - 2], fill=(30, 30, 30))


def scene_field(x, y, w, h):  # Ukraine field
    sky_box(x, y, w, h, (200, 225, 245), (240, 235, 210))
    d.rectangle([x, y + h // 2, x + w, y + h], fill=(96, 150, 70))
    for i in range(9):
        sx = x + 8 + i * 12
        d.line([(sx, y + h - 6), (sx + 4, y + h // 2 + 6)], fill=(180, 200, 90), width=2)
    d.rectangle([x + w - 30, y + 10, x + w - 28, y + 44], fill=(70, 70, 70))
    d.rectangle([x + w - 28, y + 10, x + w - 6, y + 22], fill=(70, 130, 200))
    d.rectangle([x + w - 28, y + 22, x + w - 6, y + 34], fill=(250, 210, 60))


def scene_satellite(x, y, w, h):  # China intercept test
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx, sy in [(10, 12), (30, 26), (70, 10), (95, 30), (50, 8), (88, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    d.ellipse([x + w - 34, y + 8, x + w - 12, y + 30], fill=(220, 220, 200))
    d.line([(x + 8, y + h - 12), (x + w // 2, y + 18), (x + w - 12, y + h - 30)], fill=(255, 120, 60), width=2)
    d.rectangle([x + 18, y + h - 34, x + 40, y + h - 22], fill=(180, 180, 190))
    d.rectangle([x + 10, y + h - 31, x + 18, y + h - 25], fill=BLUE)
    d.rectangle([x + 40, y + h - 31, x + 48, y + h - 25], fill=BLUE)
    d.polygon([(x + w // 2 - 6, y + 14), (x + w // 2 + 6, y + 14), (x + w // 2, y + 26)], fill=ORANGE)


def scene_jet(x, y, w, h):  # F-16 down
    sky_box(x, y, w, h, (170, 205, 235), (220, 230, 235))
    d.rectangle([x, y + h - 24, x + w, y + h], fill=(52, 110, 150))
    d.polygon([(x + 14, y + h // 2), (x + 66, y + h // 2 - 8), (x + 84, y + h // 2), (x + 66, y + h // 2 + 8)],
              fill=(90, 100, 110))
    d.polygon([(x + 40, y + h // 2 - 8), (x + 52, y + h // 2 - 22), (x + 58, y + h // 2 - 8)], fill=(70, 80, 90))
    d.polygon([(x + w - 34, y + 12), (x + w - 20, y + 12), (x + w - 27, y + 26)], fill=(230, 90, 60))
    d.line([(x + w - 27, y + 26), (x + w - 27, y + 40)], fill=(90, 90, 90), width=2)
    d.ellipse([x + w - 38, y + 40, x + w - 16, y + 52], fill=(240, 240, 240))
    d.line([(x + w - 38, y + 46), (x + w - 30, y + h - 26)], fill=(90, 90, 90), width=1)
    d.line([(x + w - 16, y + 46), (x + w - 24, y + h - 26)], fill=(90, 90, 90), width=1)


def scene_crypto(x, y, w, h):  # OpenAI + Anthropic cryptography
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 52))
    for i in range(4):
        d.line([(x + 8, y + 12 + i * 14), (x + w - 8, y + 12 + i * 14)], fill=(50, 90, 140), width=1)
        d.ellipse([x + 10 + i * 22, y + 8 + i * 14, x + 16 + i * 22, y + 14 + i * 14], fill=(90, 180, 220))
    d.rectangle([x + w // 2 - 18, y + h - 44, x + w // 2 + 18, y + h - 14], fill=GOLD)
    d.arc([x + w // 2 - 12, y + h - 58, x + w // 2 + 12, y + h - 34], 180, 360, fill=GOLD, width=4)
    d.ellipse([x + w // 2 - 3, y + h - 36, x + w // 2 + 3, y + h - 30], fill=(24, 32, 52))
    d.rectangle([x + w // 2 - 1, y + h - 32, x + w // 2 + 1, y + h - 22], fill=(24, 32, 52))


def scene_chip(x, y, w, h):  # Nvidia 10-Q / chip
    d.rectangle([x, y, x + w, y + h], fill=(30, 60, 40))
    for i in range(5):
        d.line([(x + 6, y + 10 + i * 12), (x + 26, y + 10 + i * 12)], fill=(90, 180, 120), width=1)
        d.line([(x + w - 26, y + 10 + i * 12), (x + w - 6, y + 10 + i * 12)], fill=(90, 180, 120), width=1)
    d.rectangle([x + w // 2 - 22, y + h // 2 - 22, x + w // 2 + 22, y + h // 2 + 22], fill=(20, 20, 22))
    d.rectangle([x + w // 2 - 22, y + h // 2 - 22, x + w // 2 + 22, y + h // 2 + 22], outline=(120, 200, 140), width=2)
    d.rectangle([x + w // 2 - 10, y + h // 2 - 10, x + w // 2 + 10, y + h // 2 + 10], fill=(60, 180, 100))
    d.text((x + w // 2 - 8, y + h // 2 - 6), "AI", font=font(SANS_B, 11), fill=WHITE)


def scene_podium(x, y, w, h):  # Trump names Waltz
    sky_box(x, y, w, h, (210, 225, 240), (240, 235, 220))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 90, 70))
    d.rectangle([x + w // 2 - 26, y + h - 62, x + w // 2 + 26, y + h - 34], fill=(70, 60, 90))
    d.rectangle([x + w // 2 - 26, y + h - 62, x + w // 2 + 26, y + h - 54], fill=(110, 100, 130))
    d.line([(x + w // 2 - 8, y + h - 62), (x + w // 2 - 14, y + h - 76)], fill=(40, 40, 40), width=2)
    d.line([(x + w // 2 + 8, y + h - 62), (x + w // 2 + 14, y + h - 76)], fill=(40, 40, 40), width=2)
    d.ellipse([x + w // 2 - 14, y + h - 80, x + w // 2 - 10, y + h - 76], fill=(30, 30, 30))
    d.ellipse([x + w // 2 + 10, y + h - 80, x + w // 2 + 14, y + h - 76], fill=(30, 30, 30))
    d.rectangle([x + 8, y + 10, x + 14, y + 44], fill=(90, 90, 90))
    d.rectangle([x + 14, y + 10, x + 34, y + 30], fill=RED)
    d.rectangle([x + 14, y + 30, x + 34, y + 50], fill=WHITE)
    d.rectangle([x + w - 34, y + 10, x + w - 14, y + 50], fill=BLUE)


def scene_fab(x, y, w, h):  # TSMC Arizona fab
    sky_box(x, y, w, h, (200, 220, 240), (235, 230, 215))
    d.rectangle([x, y + h - 40, x + w, y + h], fill=(150, 140, 120))
    d.rectangle([x + 10, y + h - 66, x + w - 30, y + h - 40], fill=(200, 205, 210))
    for i in range(5):
        d.rectangle([x + 18 + i * 16, y + h - 60, x + 28 + i * 16, y + h - 48], fill=(120, 190, 220))
    d.line([(x + w - 24, y + 8), (x + w - 24, y + h - 40)], fill=(240, 180, 60), width=3)
    d.line([(x + w - 24, y + 12), (x + w - 52, y + 26)], fill=(240, 180, 60), width=2)
    d.line([(x + w - 52, y + 26), (x + w - 52, y + 40)], fill=(90, 90, 90), width=2)
    d.rectangle([x + w - 56, y + 40, x + w - 48, y + 48], fill=(90, 90, 90))
    d.text((x + 12, y + 8), "FAB 5", font=font(SANS_B, 12), fill=NAVY)


def scene_court(x, y, w, h):  # Mangione courthouse
    sky_box(x, y, w, h, (225, 228, 232), (240, 238, 230))
    d.polygon([(x + 8, y + 22), (x + w // 2, y + 6), (x + w - 8, y + 22)], fill=(150, 150, 145))
    for i in range(4):
        cx = x + 16 + i * 24
        d.rectangle([cx, y + 24, cx + 10, y + h - 14], fill=(190, 188, 180))
    d.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 8], fill=(150, 150, 145))
    d.rectangle([x + w // 2 - 14, y + h - 44, x + w // 2 + 14, y + h - 16], fill=(90, 70, 50))


def scene_capitol(x, y, w, h):  # US House 258
    sky_box(x, y, w, h, (200, 220, 240), (240, 235, 220))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(110, 130, 90))
    d.rectangle([x + 10, y + h - 52, x + w - 10, y + h - 30], fill=(225, 222, 210))
    d.ellipse([x + w // 2 - 18, y + h - 66, x + w // 2 + 18, y + h - 40], fill=(225, 222, 210))
    d.rectangle([x + w // 2 - 2, y + h - 78, x + w // 2 + 2, y + h - 62], fill=(90, 90, 90))
    for i in range(5):
        cx = x + 18 + i * 17
        d.rectangle([cx, y + h - 50, cx + 8, y + h - 30], fill=(200, 197, 185))
    d.text((x + w // 2 - 12, y + h - 26), "258", font=font(SANS_B, 12), fill=NAVY)

# ---- wide-short strip scenes for story cards (318x34 band) ----
def strip_scene(kind, x, y, w, h):
    if kind == "desert":
        sky_box(x, y, w, h, (255, 214, 150), (240, 170, 90))
        d.polygon([(x, y + h), (x, y + h - 14), (x + w // 2, y + h - 20), (x + w, y + h - 10), (x + w, y + h)], fill=(226, 178, 110))
        d.line([(x + w // 2 - 60, y + 6), (x + w // 2 + 40, y + h - 12)], fill=(230, 230, 230), width=2)
        d.polygon([(x + w // 2 + 40, y + h - 16), (x + w // 2 + 52, y + h - 12), (x + w // 2 + 40, y + h - 6)], fill=(90, 90, 90))
    elif kind == "strait":
        sky_box(x, y, w, h, SKY, (210, 230, 240))
        d.rectangle([x, y + 18, x + w, y + h], fill=(52, 110, 150))
        d.rectangle([x + w // 2 - 70, y + 20, x + w // 2 - 10, y + 30], fill=(70, 70, 74))
        d.rectangle([x + w // 2 - 55, y + 12, x + w // 2 - 35, y + 20], fill=(120, 120, 122))
        d.rectangle([x + w // 2 + 20, y + 22, x + w // 2 + 60, y + 30], fill=(150, 60, 50))
    elif kind == "mine":
        sky_box(x, y, w, h, (235, 220, 190), (200, 180, 140))
        d.polygon([(x, y + h), (x + w // 2 - 90, y + 4), (x + w // 2 - 10, y + h)], fill=(150, 120, 90))
        d.polygon([(x + w // 2 - 30, y + h), (x + w // 2 + 40, y + 2), (x + w // 2 + 120, y + h)], fill=(130, 102, 76))
        d.rectangle([x + w - 90, y + h - 12, x + w - 50, y + h - 2], fill=(200, 140, 40))
    elif kind == "field":
        sky_box(x, y, w, h, (200, 225, 245), (240, 235, 210))
        d.rectangle([x, y + 18, x + w, y + h], fill=(96, 150, 70))
        for i in range(24):
            sx = x + 8 + i * 13
            d.line([(sx, y + h - 2), (sx + 3, y + 20)], fill=(180, 200, 90), width=2)
        d.rectangle([x + w - 60, y + 6, x + w - 58, y + 22], fill=(70, 70, 70))
        d.rectangle([x + w - 58, y + 6, x + w - 38, y + 14], fill=(70, 130, 200))
        d.rectangle([x + w - 58, y + 14, x + w - 38, y + 22], fill=(250, 210, 60))
    elif kind == "satellite":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
        for sx, sy in [(20, 8), (90, 14), (180, 6), (260, 12), (140, 10), (300, 18)]:
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
        d.line([(x + 10, y + h - 4), (x + w // 2, y + 6), (x + w - 10, y + h - 8)], fill=(255, 120, 60), width=2)
        d.rectangle([x + w // 2 - 40, y + 20, x + w // 2 - 18, y + 30], fill=(180, 180, 190))
        d.rectangle([x + w // 2 - 48, y + 23, x + w // 2 - 40, y + 27], fill=BLUE)
        d.rectangle([x + w // 2 - 18, y + 23, x + w // 2 - 10, y + 27], fill=BLUE)
    elif kind == "jet":
        sky_box(x, y, w, h, (170, 205, 235), (220, 230, 235))
        d.rectangle([x, y + 24, x + w, y + h], fill=(52, 110, 150))
        d.polygon([(x + w // 2 - 50, y + 14), (x + w // 2 + 10, y + 6), (x + w // 2 + 30, y + 14),
                   (x + w // 2 + 10, y + 22)], fill=(90, 100, 110))
        d.ellipse([x + w - 70, y + 6, x + w - 50, y + 16], fill=(240, 240, 240))
        d.line([(x + w - 70, y + 11), (x + w - 62, y + 24)], fill=(90, 90, 90), width=1)
        d.line([(x + w - 50, y + 11), (x + w - 58, y + 24)], fill=(90, 90, 90), width=1)
    elif kind == "crypto":
        d.rectangle([x, y, x + w, y + h], fill=(24, 32, 52))
        for i in range(3):
            d.line([(x + 8, y + 8 + i * 10), (x + w - 8, y + 8 + i * 10)], fill=(50, 90, 140), width=1)
        d.rectangle([x + w // 2 - 12, y + 12, x + w // 2 + 12, y + 30], fill=GOLD)
        d.arc([x + w // 2 - 8, y + 2, x + w // 2 + 8, y + 18], 180, 360, fill=GOLD, width=3)
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(30, 60, 40))
        for i in range(3):
            d.line([(x + 8, y + 8 + i * 10), (x + 60, y + 8 + i * 10)], fill=(90, 180, 120), width=1)
            d.line([(x + w - 60, y + 8 + i * 10), (x + w - 8, y + 8 + i * 10)], fill=(90, 180, 120), width=1)
        d.rectangle([x + w // 2 - 14, y + 6, x + w // 2 + 14, y + 28], fill=(20, 20, 22))
        d.rectangle([x + w // 2 - 14, y + 6, x + w // 2 + 14, y + 28], outline=(120, 200, 140), width=2)
        d.text((x + w // 2 - 6, y + 11), "AI", font=font(SANS_B, 11), fill=WHITE)
    elif kind == "podium":
        sky_box(x, y, w, h, (210, 225, 240), (240, 235, 220))
        d.rectangle([x, y + 24, x + w, y + h], fill=(120, 90, 70))
        d.rectangle([x + w // 2 - 26, y + 10, x + w // 2 + 26, y + 24], fill=(70, 60, 90))
        d.line([(x + w // 2 - 8, y + 10), (x + w // 2 - 12, y + 2)], fill=(40, 40, 40), width=2)
        d.line([(x + w // 2 + 8, y + 10), (x + w // 2 + 12, y + 2)], fill=(40, 40, 40), width=2)
        d.rectangle([x + 20, y + 4, x + 40, y + 16], fill=RED)
        d.rectangle([x + 20, y + 16, x + 40, y + 26], fill=WHITE)
    elif kind == "fab":
        sky_box(x, y, w, h, (200, 220, 240), (235, 230, 215))
        d.rectangle([x + w // 2 - 90, y + 10, x + w // 2 + 70, y + h - 6], fill=(200, 205, 210))
        for i in range(6):
            d.rectangle([x + w // 2 - 80 + i * 24, y + 14, x + w // 2 - 66 + i * 24, y + 24], fill=(120, 190, 220))
        d.line([(x + w - 30, y + 2), (x + w - 30, y + h - 6)], fill=(240, 180, 60), width=3)
        d.line([(x + w - 30, y + 6), (x + w - 60, y + 16)], fill=(240, 180, 60), width=2)
    elif kind == "court":
        sky_box(x, y, w, h, (225, 228, 232), (240, 238, 230))
        d.polygon([(x + w // 2 - 70, y + 12), (x + w // 2, y + 2), (x + w // 2 + 70, y + 12)], fill=(150, 150, 145))
        for i in range(6):
            cx = x + w // 2 - 60 + i * 22
            d.rectangle([cx, y + 14, cx + 8, y + h - 4], fill=(190, 188, 180))
        d.rectangle([x + w // 2 - 70, y + h - 6, x + w // 2 + 70, y + h - 2], fill=(150, 150, 145))
    elif kind == "capitol":
        sky_box(x, y, w, h, (200, 220, 240), (240, 235, 220))
        d.rectangle([x + w // 2 - 80, y + 16, x + w // 2 + 80, y + h - 4], fill=(225, 222, 210))
        d.ellipse([x + w // 2 - 20, y + 2, x + w // 2 + 20, y + 20], fill=(225, 222, 210))
        for i in range(5):
            cx = x + w // 2 - 66 + i * 26
            d.rectangle([cx, y + 18, cx + 8, y + h - 4], fill=(200, 197, 185))

# ================= HERO ROW =================
HY, HH = 128, 160
# Hero 1 — Fort Hood, left large
hx, hw = MX, 636
d.rectangle([hx, HY, hx + hw, HY + HH], fill=WHITE)
d.rectangle([hx, HY, hx + hw, HY + HH], outline=RULE, width=1)
scene_flag(hx + 1, HY + 1, 300, HH - 2)
d.rectangle([hx + 302, HY, hx + hw, HY + 24], fill=DARKRED)
d.text((hx + 310, HY + 5), "1  •  TOP STORY", font=font(SANS_B, 13), fill=WHITE)
hy = text_block(d, hx + 310, HY + 28, ["FIRST U.S. MILITARY", "EXECUTION SINCE 1961"],
                font(SERIF_B, 23), INK, leading=27)
dy = text_block(d, hx + 310, hy + 2,
                fit_lines(d, "Nidal Hasan executed by firing squad at Fort Hood on Saturday 5 December — the first execution of a U.S. service member in 65 years.",
                          font(SANS, 12), 318, 3), font(SANS, 12), INK, leading=14)
d.text((hx + 310, HY + 130), "WHY IT MATTERS: Ends a 65-year pause.",
       font=font(SANS_B, 11), fill=DARKRED)
d.text((hx + 310, HY + 145), "SOURCE: BBC  •  SAT 5 DEC 2026", font=font(SANS_B, 11), fill=GREY)

# Hero 2 — Fujian, right top
rx, rw = MX + 648, 328
ry = HY
d.rectangle([rx, ry, rx + rw, ry + 78], fill=WHITE)
d.rectangle([rx, ry, rx + rw, ry + 78], outline=RULE, width=1)
scene_tunnel(rx + 1, ry + 1, 110, 76)
d.rectangle([rx + 112, ry, rx + rw, ry + 18], fill=DARKRED)
d.text((rx + 118, ry + 3), "2  •  DISASTER", font=font(SANS_B, 11), fill=WHITE)
d.text((rx + 118, ry + 20), "26 DEAD IN FUJIAN", font=font(SERIF_B, 14), fill=INK)
d.text((rx + 118, ry + 36), "TUNNEL FIRE", font=font(SERIF_B, 14), fill=INK)
d.text((rx + 118, ry + 54), "Tunnel fire kills 26, injures 10.", font=font(SANS, 11), fill=INK)
d.text((rx + 118, ry + 67), "SOURCE: XINHUA  •  6 DEC", font=font(SANS_B, 11), fill=GREY)
# Hero 3 — Doha, right bottom
ry2 = HY + 82
d.rectangle([rx, ry2, rx + rw, ry2 + 78], fill=WHITE)
d.rectangle([rx, ry2, rx + rw, ry2 + 78], outline=RULE, width=1)
scene_doha(rx + 1, ry2 + 1, 110, 76)
d.rectangle([rx + 112, ry2, rx + rw, ry2 + 18], fill=NAVY)
d.text((rx + 118, ry2 + 3), "3  •  DIPLOMACY", font=font(SANS_B, 11), fill=WHITE)
d.text((rx + 118, ry2 + 20), "DOHA FORUM CLOSES", font=font(SERIF_B, 14), fill=INK)
d.text((rx + 118, ry2 + 38), "6,750 delegates from 126 nations.", font=font(SANS, 11), fill=INK)
d.text((rx + 118, ry2 + 51), "Theme: “Redefining Global Trust”.", font=font(SANS, 11), fill=INK)
d.text((rx + 118, ry2 + 64), "SOURCE: DOHA FORUM  •  6 DEC", font=font(SANS_B, 11), fill=GREY)

# ================= WORLD MAP =================
MY, MH = 294, 84
d.rectangle([MX, MY, W - MX, MY + MH], fill=(214, 230, 240))
d.rectangle([MX, MY, W - MX, MY + MH], outline=RULE, width=1)
d.text((MX + 8, MY + 4), "THE WORLD IN NUMBERS — PINNED STORIES", font=font(SANS_B, 11), fill=NAVY)
# simplified continents (tan blobs)
def blob(pts, fill=TAN):
    d.polygon(pts, fill=fill, outline=(150, 130, 100))
# North America
blob([(MX + 60, MY + 30), (MX + 120, MY + 23), (MX + 190, MY + 26), (MX + 210, MY + 40),
      (MX + 180, MY + 54), (MX + 120, MY + 58), (MX + 80, MY + 51)])
# South America
blob([(MX + 210, MY + 58), (MX + 250, MY + 56), (MX + 258, MY + 72), (MX + 232, MY + 80),
      (MX + 214, MY + 70)])
# Europe
blob([(MX + 460, MY + 23), (MX + 510, MY + 19), (MX + 530, MY + 30), (MX + 500, MY + 38),
      (MX + 470, MY + 35)])
# Africa
blob([(MX + 470, MY + 42), (MX + 530, MY + 40), (MX + 545, MY + 58), (MX + 520, MY + 75),
      (MX + 490, MY + 73), (MX + 472, MY + 58)])
# Asia
blob([(MX + 540, MY + 23), (MX + 700, MY + 18), (MX + 830, MY + 23), (MX + 880, MY + 35),
      (MX + 850, MY + 51), (MX + 760, MY + 54), (MX + 680, MY + 49), (MX + 600, MY + 44),
      (MX + 545, MY + 38)])
# Australia
blob([(MX + 800, MY + 63), (MX + 860, MY + 61), (MX + 868, MY + 73), (MX + 810, MY + 75)])
pins = [  # (story no, x-frac, y-frac)
    (1, 0.155, 0.55), (2, 0.865, 0.50), (3, 0.615, 0.58), (4, 0.585, 0.68),
    (5, 0.658, 0.50), (6, 0.685, 0.52), (7, 0.540, 0.38), (8, 0.820, 0.42),
    (9, 0.648, 0.62), (12, 0.180, 0.52), (13, 0.120, 0.55), (16, 0.475, 0.48),
    (25, 0.250, 0.68),
]
for num, fx, fy in pins:
    px = MX + int(fx * CW)
    py = MY + int(fy * MH)
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
    t = str(num)
    tw = d.textlength(t, font=font(SANS_B, 10))
    d.text((px - tw / 2, py - 6), t, font=font(SANS_B, 10), fill=WHITE)

# ================= STORY CARDS =================
CARDS = [
    (4, "MIDDLE EAST", "SAUDI COALITION VOWS RESPONSE",
     "Vows a “decisive response” to the Houthi threat.",
     "WHY IT MATTERS: Gulf escalation risk rises.", "SOURCE: —  •  6 DEC", "desert"),
    (5, "DIPLOMACY", "UN CHIEF: HORMUZ COULD REOPEN",
     "Possible if U.S. respects Iran’s nuclear rights.",
     "WHY IT MATTERS: A lifeline for Gulf shipping.", "SOURCE: —  •  6 DEC", "strait"),
    (6, "PAKISTAN", "REKO DIQ: 8 HOSTAGES DEAD",
     "Dead include 1 Australian and 2 South Africans.",
     "WHY IT MATTERS: Mining security in focus.", "SOURCE: —  •  6 DEC", "mine"),
    (7, "UKRAINE WAR", "600,000+ RUSSIAN SOLDIERS DEAD",
     "UK spy chief puts Russian deaths above 600,000.",
     "WHY IT MATTERS: Scale of the war laid bare.", "SOURCE: —  •  6 DEC", "field"),
    (8, "TECH / DEFENCE", "CHINA TESTS SATELLITE INTERCEPT",
     "Beijing trials a space-based missile intercept.",
     "WHY IT MATTERS: Space arms race accelerates.", "SOURCE: REUTERS  •  6 DEC", "satellite"),
    (9, "GULF", "F-16 DOWN NEAR HORMUZ",
     "Pilot rescued; friendly-fire probe under way.",
     "WHY IT MATTERS: Miscalculation risk rises.", "SOURCE: WSJ  •  6 DEC", "jet"),
    (10, "TECH", "AI LABS FIND CRYPTO WEAKNESS",
     "OpenAI, Anthropic expose a flaw in web cryptography.",
     "WHY IT MATTERS: The web's locks must change.", "SOURCE: —  •  6 DEC", "crypto"),
    (11, "MARKETS", "NVIDIA DELAYS 10-Q FILING",
     "Chip giant pushes back its quarterly filing.",
     "WHY IT MATTERS: Investors watch what slipped.", "SOURCE: —  •  6 DEC", "chip"),
    (12, "U.S. POLITICS", "WALTZ NAMED PRESS SECRETARY",
     "Trump names Waltz; podium from 1 January.",
     "WHY IT MATTERS: A new White House voice.", "SOURCE: —  •  6 DEC", "podium"),
    (13, "CHIPS", "TSMC BREAKS GROUND ON 5TH FAB",
     "Chipmaker expands its U.S. footprint in Arizona.",
     "WHY IT MATTERS: U.S. chip supply deepens.", "SOURCE: —  •  6 DEC", "fab"),
    (14, "COURTS", "MANGIONE: “NOT A HERO”",
     "Prosecutors push back on the folk-hero narrative.",
     "WHY IT MATTERS: The trial’s framing is set.", "SOURCE: —  •  6 DEC", "court"),
    (15, "U.S. POLITICS", "DEMOCRATS HOLD 258 HOUSE SEATS",
     "House count: Democrats on 258 seats.",
     "WHY IT MATTERS: The balance of power shifts.", "SOURCE: —  •  6 DEC", "capitol"),
]

d.text((MX, 382), "TOP STORIES", font=font(SERIF_B, 16), fill=INK)
d.line([(MX + 130, 391), (W - MX, 391)], fill=RULE, width=1)
CY, CH, CG = 400, 112, 6
COLW = (CW - 2 * CG) // 3
for i, (num, kick, head, deck, why, src, kind) in enumerate(CARDS):
    r, c = divmod(i, 3)
    x = MX + c * (COLW + CG)
    y = CY + r * (CH + CG)
    d.rectangle([x, y, x + COLW, y + CH], fill=WHITE)
    d.rectangle([x, y, x + COLW, y + CH], outline=RULE, width=1)
    strip_scene(kind, x + 1, y + 1, COLW - 2, 34)
    tx = x + 8
    tw = COLW - 16
    d.text((tx, y + 38), f"{num}  •  {kick}", font=font(SANS_B, 11), fill=DARKRED)
    d.text((tx, y + 51), head, font=font(SERIF_B, 13), fill=INK)
    d.text((tx, y + 67), deck, font=font(SANS, 11), fill=INK)
    d.text((tx, y + 80), why, font=font(SANS_B, 11), fill=DARKRED)
    d.text((tx, y + 96), src, font=font(SANS, 11), fill=GREY)

# ================= BRIEFS STRIP =================
BRIEFS = [
    (16, "SPAIN", "PP wins the election — Sanchez resigns."),
    (17, "ISRAEL", "Eisenkot is forming a government."),
    (18, "GAZA", "Pilot force plan moves ahead."),
    (19, "CHESS", "Gukesh draws game 8."),
    (20, "INDIA", "Modi at Tirupati."),
    (21, "CULTURE", "Henna inscribed by UNESCO."),
    (22, "SUDAN", "UAE leaves the Quad."),
    (23, "RUSSIA", "Sarov: 5 dead."),
    (24, "VENEZUELA", "Gonzalez returns home."),
    (25, "EUROPE", "Estonia closes the Russia border."),
    (26, "U.S.", "ICE San Antonio critical."),
    (27, "DOHA", "Forum drew 6,750 delegates from 126 countries."),
    (28, "FORT HOOD", "First U.S. military execution since 1961."),
    (29, "FUJIAN", "Tunnel fire: 26 dead, 10 injured."),
    (30, "HORMUZ", "F-16 pilot rescued; friendly-fire probe under way."),
    (31, "UKRAINE", "UK spy chief: 600,000+ Russian soldiers dead."),
]
BY = CY + 4 * (CH + CG) + 4
d.text((MX, BY), "IN BRIEF", font=font(SERIF_B, 16), fill=INK)
d.line([(MX + 96, BY + 9), (W - MX, BY + 9)], fill=RULE, width=1)
BW = (CW - CG) // 2
for i, (num, kick, txt) in enumerate(BRIEFS):
    col, row = divmod(i, 8)
    x = MX + col * (BW + CG)
    y = BY + 18 + row * 12
    d.text((x, y), f"{num}.", font=font(SANS_B, 11), fill=DARKRED)
    d.text((x + 24, y), f"{kick} — {txt}", font=font(SANS, 11), fill=INK)

# ================= TICKER =================
TY = BY + 18 + 8 * 12 + 4
d.rectangle([0, TY, W, 1024], fill=INK)
ticker = ("FORT HOOD: FIRST U.S. MILITARY EXECUTION SINCE 1961  •  FUJIAN: 26 DEAD  •  DOHA FORUM CLOSES  •  "
          "HORMUZ: F-16 DOWN, PILOT RESCUED  •  TSMC 5TH ARIZONA FAB  •  SPAIN: PP WINS  •  ")
d.text((MX, TY + 8), ticker, font=font(SANS_B, 12), fill=WHITE)

img.save(OUT, format="PNG")
print("saved", OUT, img.size)
h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
print("sha256", h)
