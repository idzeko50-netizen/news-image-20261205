#!/usr/bin/env python3
"""Draw the news-image-20261205 front page: one image summing up
Saturday 5 December 2026's world news. PIL only, stdlib otherwise.
Every illustration is drawn in code; no photographs, no downloads.
Output: entry/entry.png, 1024x1024, under 1 MiB."""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 227)
INK = (26, 23, 18)
RED = (163, 22, 33)
MUTED = (107, 98, 87)
RULE = (26, 23, 18)
SKY = (178, 205, 224)
SEA = (64, 110, 138)
GRASS = (96, 138, 76)
SAND = (214, 196, 150)
DARK = (43, 48, 58)
GOLD = (201, 162, 39)
ORANGE = (214, 110, 44)
WHITE = (252, 250, 244)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_I = os.path.join(FONT_DIR, "DejaVuSerif-Italic.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines, what):
    lines = wrap(draw, text, fnt, max_w)
    assert len(lines) <= max_lines, "%s needs %d lines: %r" % (
        what, len(lines), text)
    for line in lines:
        assert draw.textlength(line, font=fnt) <= max_w, (
            "%s line too wide: %r" % (what, line))
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = fnt.size + 3
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_canvas(w, h):
    img = Image.new("RGB", (w, h), PAPER)
    return img, ImageDraw.Draw(img)


def clip_paste(base, scene_img, box):
    """Paste a scene clipped exactly to its panel box."""
    base.paste(scene_img, box)


# ---------------------------------------------------------------- scenes
def scene_cuba(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h * 0.62], fill=SKY)
    d.ellipse([w - 52, 8, w - 14, 46], fill=(250, 226, 130))
    d.rectangle([0, h * 0.62, w, h], fill=SEA)
    # Havana capitol dome on the shore
    d.rectangle([12, h - 34, w - 12, h - 26], fill=SAND)
    d.rectangle([w * 0.14, h - 62, w * 0.30, h - 34], fill=(196, 178, 150))
    d.pieslice([w * 0.16, h - 84, w * 0.28, h - 52], 180, 360,
               fill=(168, 148, 116))
    d.rectangle([w * 0.215, h - 96, w * 0.225, h - 84], fill=(168, 148, 116))
    # small propeller plane dropping leaflets
    px, py = int(w * 0.52), int(h * 0.22)
    d.ellipse([px - 34, py - 6, px + 34, py + 8], fill=WHITE)
    d.ellipse([px + 26, py - 14, px + 40, py + 10], fill=WHITE)
    d.rectangle([px - 44, py - 2, px - 30, py + 2], fill=DARK)
    d.rectangle([px - 8, py - 18, px + 2, py + 12], fill=(120, 40, 40))
    for i, (lx, ly) in enumerate([(px - 20, py + 26), (px + 4, py + 34),
                                 (px + 26, py + 28), (px - 34, py + 44)]):
        d.rectangle([lx, ly, lx + 12, ly + 16], fill=WHITE,
                    outline=MUTED)
        d.line([lx + 2, ly + 4, lx + 10, ly + 4], fill=MUTED)
        d.line([lx + 2, ly + 8, lx + 10, ly + 8], fill=MUTED)
    return img


def scene_riyadh(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=(24, 28, 44))
    for (sx, sy) in [(18, 14), (70, 30), (150, 10), (230, 26), (290, 12)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    # Riyadh tower silhouettes
    d.rectangle([14, h - 52, 46, h], fill=(52, 58, 78))
    d.polygon([(46, h - 52), (60, h - 78), (74, h - 52)], fill=(52, 58, 78))
    d.rectangle([w - 60, h - 44, w - 22, h], fill=(52, 58, 78))
    # incoming missile arc with flame
    d.arc([w * 0.30, -h * 0.55, w * 1.05, h * 0.75], 200, 330,
          fill=(240, 200, 90), width=3)
    mx, my = int(w * 0.72), int(h * 0.30)
    d.polygon([(mx, my - 16), (mx + 7, my + 6), (mx, my + 2),
               (mx - 7, my + 6)], fill=(220, 220, 220))
    d.polygon([(mx - 6, my + 6), (mx, my + 18), (mx + 6, my + 6)],
              fill=ORANGE)
    # interceptor burst
    bx, by = int(w * 0.42), int(h * 0.52)
    for ang in range(0, 360, 45):
        import math
        r = 16
        x2 = bx + int(r * math.cos(math.radians(ang)))
        y2 = by + int(r * math.sin(math.radians(ang)))
        d.line([bx, by, x2, y2], fill=GOLD, width=3)
    d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=GOLD)
    d.text((8, h - 18), "INTERCEPTED", font=font(SANS_B, 11),
           fill=(240, 200, 90))
    return img


def scene_kyiv(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h * 0.55], fill=(196, 200, 208))
    d.rectangle([0, h * 0.55, w, h], fill=(120, 118, 110))
    # buildings, one carrying the German flag
    d.rectangle([10, h * 0.42, 62, h * 0.92], fill=(90, 86, 92))
    d.rectangle([72, h * 0.30, 128, h * 0.92], fill=(70, 66, 74))
    d.rectangle([140, h * 0.48, 196, h * 0.92], fill=(90, 86, 92))
    d.rectangle([206, h * 0.36, 262, h * 0.92], fill=(70, 66, 74))
    d.rectangle([272, h * 0.50, w - 10, h * 0.92], fill=(90, 86, 92))
    for bx in (16, 80, 148, 214, 280):
        for by in (int(h * 0.46), int(h * 0.58), int(h * 0.70)):
            d.rectangle([bx, by, bx + 12, by + 8], fill=(240, 220, 120))
    # German embassy flag on the middle building
    d.rectangle([88, h * 0.18, 92, h * 0.30], fill=INK)
    d.rectangle([92, h * 0.18, 122, h * 0.22], fill=(20, 20, 20))
    d.rectangle([92, h * 0.22, 122, h * 0.26], fill=(200, 30, 30))
    d.rectangle([92, h * 0.26, 122, h * 0.30], fill=(240, 200, 40))
    # explosion burst over the skyline
    ex, ey = int(w * 0.62), int(h * 0.24)
    for r, col in [(26, ORANGE), (18, (240, 160, 60)), (10, (250, 220, 120))]:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=col)
    return img


def scene_chess(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=(58, 84, 66))
    bs = min(w, h) - 8
    ox, oy = (w - bs) // 2, (h - bs) // 2
    sq = bs // 8
    for r in range(8):
        for c in range(8):
            col = (238, 228, 200) if (r + c) % 2 == 0 else (52, 58, 66)
            d.rectangle([ox + c * sq, oy + r * sq,
                         ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    # two kings facing off: triangle body + round head + cross
    for kx, ky, col in [(ox + 2 * sq, oy + 2 * sq, (240, 240, 240)),
                        (ox + 5 * sq, oy + 5 * sq, (30, 30, 34))]:
        cx = kx + sq // 2
        d.polygon([(cx - sq // 2 + 1, ky + sq), (cx + sq // 2 - 1, ky + sq),
                   (cx, ky + 2)], fill=col)
        d.ellipse([cx - 3, ky - 1, cx + 3, ky + 5], fill=col)
        d.line([cx, ky - 4, cx, ky], fill=col, width=2)
        d.line([cx - 3, ky - 2, cx + 3, ky - 2], fill=col, width=2)
    d.text((8, h - 16), "5.5 – 3.5", font=font(SANS_B, 12), fill=WHITE)
    return img


def scene_jobs(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=(232, 226, 210))
    d.line([14, h - 26, w - 10, h - 26], fill=INK, width=2)
    bars = [(0.18, 26, GRASS), (0.36, 34, GRASS), (0.54, 22, GRASS),
            (0.72, -8, RED)]
    for fx, val, col in bars:
        bx = int(w * fx)
        if val >= 0:
            top, bot = h - 26 - val, h - 26
        else:
            top, bot = h - 26, h - 26 - val
        d.rectangle([bx, top, bx + 34, bot], fill=col)
    d.text((10, h - 16), "US PAYROLLS", font=font(SANS_B, 10), fill=MUTED)
    return img


def scene_knesset(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h * 0.6], fill=SKY)
    d.rectangle([0, h * 0.6, w, h], fill=GRASS)
    # parliament building with columns
    d.rectangle([w * 0.18, h * 0.34, w * 0.82, h * 0.78], fill=(226, 220, 200))
    d.polygon([(w * 0.14, h * 0.34), (w * 0.5, h * 0.14),
               (w * 0.86, h * 0.34)], fill=(200, 192, 168))
    for i in range(5):
        cx = int(w * (0.26 + i * 0.12))
        d.rectangle([cx, int(h * 0.40), cx + 10, int(h * 0.74)],
                    fill=(250, 246, 232))
    # ballot box in front
    d.rectangle([int(w * 0.42), int(h * 0.80), int(w * 0.58), int(h * 0.94)],
                fill=(120, 40, 40))
    d.rectangle([int(w * 0.46), int(h * 0.76), int(w * 0.54), int(h * 0.80)],
                fill=WHITE)
    return img


def scene_papua(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=SEA)
    # rough Papua island shape
    d.polygon([(int(w * 0.08), int(h * 0.55)), (int(w * 0.22), int(h * 0.30)),
               (int(w * 0.45), int(h * 0.26)), (int(w * 0.70), int(h * 0.34)),
               (int(w * 0.92), int(h * 0.30)), (int(w * 0.96), int(h * 0.48)),
               (int(w * 0.78), int(h * 0.62)), (int(w * 0.55), int(h * 0.72)),
               (int(w * 0.30), int(h * 0.78)), (int(w * 0.10), int(h * 0.68))],
              fill=GRASS)
    d.ellipse([int(w * 0.30), int(h * 0.34), int(w * 0.44), int(h * 0.48)],
              fill=(70, 110, 56))
    d.ellipse([int(w * 0.58), int(h * 0.40), int(w * 0.72), int(h * 0.54)],
              fill=(70, 110, 56))
    for (mx, my) in [(0.30, 0.45), (0.55, 0.50), (0.78, 0.44)]:
        x, y = int(w * mx), int(h * my)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=RED)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=WHITE)
    d.text((8, h - 18), "62 KILLED", font=font(SANS_B, 12), fill=WHITE)
    return img


def scene_sarov(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h * 0.62], fill=(210, 206, 196))
    d.rectangle([0, h * 0.62, w, h], fill=(150, 146, 136))
    # cooling tower
    d.polygon([(int(w * 0.30), int(h * 0.30)), (int(w * 0.44), int(h * 0.30)),
               (int(w * 0.50), int(h * 0.80)), (int(w * 0.24), int(h * 0.80))],
              fill=(226, 222, 210))
    d.rectangle([int(w * 0.62), int(h * 0.42), int(w * 0.80), int(h * 0.80)],
                fill=(110, 106, 100))
    # flame and warning triangle
    fx, fy = int(w * 0.71), int(h * 0.34)
    d.polygon([(fx, fy - 16), (fx + 12, fy + 8), (fx - 12, fy + 8)],
              fill=ORANGE)
    d.polygon([(fx, fy - 8), (fx + 6, fy + 6), (fx - 6, fy + 6)],
              fill=(250, 220, 120))
    tx, ty = int(w * 0.14), int(h * 0.30)
    d.polygon([(tx, ty - 14), (tx + 15, ty + 12), (tx - 15, ty + 12)],
              outline=RED, width=3)
    d.text((tx - 2, ty - 2), "!", font=font(SANS_B, 14), fill=RED)
    return img


def scene_hormuz(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h * 0.5], fill=SKY)
    d.rectangle([0, h * 0.5, w, h], fill=SEA)
    d.ellipse([w - 46, 10, w - 12, 44], fill=(250, 226, 130))
    # strait narrows between two headlands
    d.polygon([(0, int(h * 0.42)), (int(w * 0.34), int(h * 0.42)),
               (int(w * 0.22), h), (0, h)], fill=SAND)
    d.polygon([(w, int(h * 0.42)), (int(w * 0.66), int(h * 0.42)),
               (int(w * 0.78), h), (w, h)], fill=SAND)
    # small drone boat in the strait
    bx, by = int(w * 0.46), int(h * 0.66)
    d.polygon([(bx - 22, by), (bx + 22, by), (bx + 12, by + 10),
               (bx - 12, by + 10)], fill=(60, 60, 66))
    d.rectangle([bx - 4, by - 12, bx + 4, by], fill=(60, 60, 66))
    d.ellipse([bx - 3, by - 16, bx + 3, by - 10], fill=RED)
    # US ship on the horizon
    d.rectangle([int(w * 0.10), int(h * 0.44), int(w * 0.26), int(h * 0.50)],
                fill=DARK)
    d.rectangle([int(w * 0.16), int(h * 0.38), int(w * 0.20), int(h * 0.44)],
                fill=DARK)
    return img


def scene_forthood(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=(232, 226, 210))
    # courthouse columns
    d.rectangle([int(w * 0.14), int(h * 0.30), int(w * 0.86), int(h * 0.36)],
                fill=(200, 192, 168))
    for i in range(4):
        cx = int(w * (0.20 + i * 0.18))
        d.rectangle([cx, int(h * 0.36), cx + 12, int(h * 0.82)],
                    fill=(250, 246, 232))
    d.rectangle([int(w * 0.10), int(h * 0.82), int(w * 0.90), int(h * 0.90)],
                fill=(200, 192, 168))
    # scales of justice
    sx, sy = int(w * 0.50), int(h * 0.16)
    d.line([sx, sy - 8, sx, sy + 8], fill=INK, width=2)
    d.line([sx - 14, sy - 8, sx + 14, sy - 8], fill=INK, width=2)
    d.polygon([(sx - 20, sy + 2), (sx - 8, sy + 2), (sx - 14, sy + 10)],
              fill=GOLD)
    d.polygon([(sx + 8, sy + 2), (sx + 20, sy + 2), (sx + 14, sy + 10)],
              fill=GOLD)
    return img


def scene_ebola(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=(30, 60, 58))
    # spiky virus spheres
    import math
    for (cx, cy, r) in [(0.28, 0.34, 22), (0.68, 0.30, 18), (0.50, 0.68, 26)]:
        x, y = int(w * cx), int(h * cy)
        for ang in range(0, 360, 30):
            x2 = x + int((r + 7) * math.cos(math.radians(ang)))
            y2 = y + int((r + 7) * math.sin(math.radians(ang)))
            d.line([x, y, x2, y2], fill=(120, 190, 140), width=2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(52, 130, 96))
        d.ellipse([x - r // 2, y - r // 2, x - r // 4, y - r // 4],
                  fill=(120, 190, 140))
    # medical cross
    d.rectangle([w - 34, 8, w - 22, 32], fill=WHITE)
    d.rectangle([w - 40, 14, w - 16, 26], fill=WHITE)
    d.text((8, h - 18), "12,515 CASES", font=font(SANS_B, 12), fill=WHITE)
    return img


def scene_nvidia(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h], fill=(24, 28, 34))
    # chip with pins
    cx, cy = w // 2, h // 2 - 6
    for i in range(5):
        x = cx - 44 + i * 20
        d.line([x, cy - 44, x, cy - 32], fill=(140, 150, 160), width=3)
        d.line([x, cy + 32, x, cy + 44], fill=(140, 150, 160), width=3)
        y = cy - 44 + i * 20
        d.line([cx - 44, y, cx - 32, y], fill=(140, 150, 160), width=3)
        d.line([cx + 32, y, cx + 44, y], fill=(140, 150, 160), width=3)
    d.rectangle([cx - 32, cy - 32, cx + 32, cy + 32], fill=(52, 130, 96))
    d.rectangle([cx - 20, cy - 20, cx + 20, cy + 20], fill=(30, 80, 60))
    d.text((cx - 8, cy - 8), "AI", font=font(SANS_B, 14), fill=WHITE)
    # downward arrow
    ax = int(w * 0.84)
    d.line([ax, 12, ax, h - 30], fill=RED, width=4)
    d.polygon([(ax - 8, h - 38), (ax + 8, h - 38), (ax, h - 22)], fill=RED)
    d.text((8, h - 18), "FILING DELAYED", font=font(SANS_B, 11),
           fill=(240, 200, 90))
    return img


def scene_wbbl(w, h):
    img, d = scene_canvas(w, h)
    d.rectangle([0, 0, w, h * 0.55], fill=(28, 40, 66))
    d.rectangle([0, h * 0.55, w, h], fill=(70, 130, 70))
    for (sx, sy) in [(20, 12), (70, 26), (150, 10), (220, 22)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    # floodlight towers
    for fx in (int(w * 0.12), int(w * 0.88)):
        d.line([fx, int(h * 0.10), fx, int(h * 0.55)], fill=INK, width=3)
        d.ellipse([fx - 10, int(h * 0.06), fx + 10, int(h * 0.16)],
                  fill=(250, 240, 180))
    # stumps, bat and ball
    bx = int(w * 0.30)
    for i in range(3):
        d.rectangle([bx + i * 8, int(h * 0.72), bx + i * 8 + 5, int(h * 0.92)],
                    fill=(240, 210, 120))
    d.rectangle([int(w * 0.62), int(h * 0.40), int(w * 0.68), int(h * 0.86)],
                fill=(200, 170, 120))
    d.rectangle([int(w * 0.60), int(h * 0.34), int(w * 0.70), int(h * 0.42)],
                fill=(200, 170, 120))
    d.ellipse([int(w * 0.78), int(h * 0.80), int(w * 0.78) + 14,
               int(h * 0.80) + 14], fill=RED)
    d.line([int(w * 0.20), int(h * 0.68), int(w * 0.80), int(h * 0.68)],
           fill=WHITE, width=2)
    return img

# ---------------------------------------------------------------- layout
# Continent outlines on an equirectangular map (lon -170..190 -> x).
MAP_X, MAP_Y, MAP_W, MAP_H = 20, 770, 340, 114


def lonlat_to_xy(lon, lat):
    x = MAP_X + (lon + 170) / 360.0 * MAP_W
    y = MAP_Y + (90 - lat) / 180.0 * MAP_H
    return int(x), int(y)


CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
     (-85, 66), (-80, 73), (-65, 60), (-55, 47), (-70, 42),
     (-75, 35), (-80, 26), (-90, 21), (-97, 26), (-105, 20),
     (-110, 23), (-117, 33), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-168, 66)],
    # Greenland
    [(-58, 64), (-45, 60), (-30, 68), (-22, 70), (-30, 76),
     (-50, 76), (-58, 72), (-58, 64)],
    # South America
    [(-79, 9), (-62, 10), (-52, 5), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -52),
     (-73, -37), (-70, -20), (-80, -4), (-79, 9)],
    # Africa
    [(-17, 15), (-10, 31), (10, 37), (20, 32), (32, 31), (43, 12),
     (51, 11), (48, -1), (40, -15), (33, -26), (20, -35), (12, -18),
     (9, 4), (-8, 5), (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (45, 68),
     (60, 69), (75, 73), (90, 75), (110, 74), (130, 72), (150, 70),
     (170, 66), (178, 65), (162, 60), (158, 52), (142, 50), (140, 40),
     (135, 35), (127, 35), (122, 31), (120, 23), (109, 18), (105, 9),
     (100, 7), (97, 16), (92, 21), (88, 22), (80, 13), (77, 8),
     (73, 20), (67, 25), (61, 25), (57, 26), (52, 26), (48, 29),
     (44, 29), (43, 12), (39, 21), (35, 28), (36, 36), (30, 36),
     (26, 40), (23, 36), (19, 42), (12, 44), (8, 44), (3, 43),
     (-2, 37), (-6, 36), (-10, 36)],
    # Australia
    [(114, -22), (114, -32), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -27), (146, -19),
     (142, -11), (135, -12), (130, -13), (126, -14), (122, -17),
     (114, -22)],
    # UK + Japan dots (drawn as small blobs)
    [(-5, 50), (-3, 53), (-1, 57), (-4, 58), (-6, 55), (-5, 50)],
    [(130, 31), (132, 33), (136, 35), (139, 36), (141, 39),
     (141, 42), (140, 44), (137, 42), (133, 37), (130, 33)],
]

# (lon, lat, label dx, label dy) for the 13 featured stories.
PINS = [
    (-82.4, 23.1, 26, -14),    # Havana
    (46.7, 24.7, 18, 16),      # Riyadh
    (30.5, 50.4, 20, -16),     # Kyiv
    (6.1, 46.2, 18, 14),       # Geneva
    (-77.0, 38.9, 22, -16),    # Washington
    (35.2, 31.8, 20, 12),      # Jerusalem
    (140.7, -4.0, 24, 10),     # Papua
    (43.3, 54.9, 22, -16),     # Sarov
    (56.5, 26.5, 22, 14),      # Hormuz
    (-97.8, 31.1, 24, 8),      # Fort Hood
    (25.0, -2.0, 24, -14),     # DRC
    (-122.0, 37.4, 26, -14),   # California
    (151.2, -33.9, 24, 10),    # Sydney
]

FEATURED = [
    # (scene fn, tag, headline, deck, large?)
    (scene_cuba, "HAVANA · AMERICAS",
     "Leaflet plane flies over Havana",
     "Cuba denounces a \u201cflagrant violation\u201d of its airspace as a "
     "small plane drops pro-democracy leaflets.", True),
    (scene_riyadh, "RIYADH · MIDDLE EAST",
     "Saudi defences down Houthi missile",
     "The coalition says a ballistic missile aimed at the Riyadh region "
     "was intercepted early on Saturday.", True),
    (scene_kyiv, "KYIV · EUROPE",
     "Strikes kill 25; embassy hit",
     "25 killed across Ukraine; Berlin summons Moscow\u2019s envoy after "
     "the embassy is hit.", True),
    (scene_chess, "GENEVA · EUROPE",
     "Chess: Game 9 drawn",
     "Sindarov still leads Gukesh 5.5\u20133.5 after a wild 41-move draw.",
     False),
    (scene_jobs, "WASHINGTON · AMERICAS",
     "US jobs: \u22126,000 in November",
     "Jobless rate falls to 4.0% as the workforce shrinks.", False),
    (scene_knesset, "JERUSALEM · MIDDLE EAST",
     "Eisenkot rejects unity offer",
     "He will put his minority government to a vote.", False),
    (scene_papua, "PAPUA · ASIA",
     "Papua unrest kills 62",
     "At least 62 people died in a week of violence in Papua.", False),
    (scene_sarov, "SAROV · EUROPE",
     "Fire kills 5 at Sarov centre",
     "Munitions blast at the centre; no radiation risk.", False),
    (scene_hormuz, "HORMUZ · MIDDLE EAST",
     "US sinks 2nd Iran sea drone",
     "It was laying mines in the strait; the second in a week.", False),
    (scene_forthood, "TEXAS · AMERICAS",
     "Fort Hood execution cleared",
     "Court lets the execution go ahead, set for today in Texas.",
     False),
    (scene_ebola, "DRC · AFRICA",
     "Ebola tops 12,500 cases",
     "6,166 dead; the DRC is the only country still transmitting.",
     False),
    (scene_nvidia, "CALIFORNIA · AMERICAS",
     "Nvidia delays its filing",
     "The chipmaker holds its report as the board probes Huang.",
     False),
    (scene_wbbl, "SYDNEY · OCEANIA",
     "WBBL final tonight",
     "Sixers meet Scorchers at North Sydney Oval for the title.",
     False),
]

INDEX = [
    "OECD lifts world growth call to 3.2%",
    "Lagarde elected chair of the WEF",
    "UK, France deny \u201cphantom\u201d Ukraine call",
    "Trump: Putin unlikely at Florida G20",
    "Judge: Trump may close Kennedy Center",
    "Japan court recognises overseas same-sex marriage",
    "Joshua Wong appeals 10-year sentence",
    "Abby Choi verdict: three jailed for life",
    "Nikkei plunges below 60,000, down 2.7%",
    "Cheetah births four cubs at Kuno; India total 66",
    "Syria won\u2019t pay Assad-era debts to Russia, Iran",
    "Europe urged to bolster AI cybersecurity",
    "Russian ship sails Senkaku contiguous zone",
    "Japan, Tonga agree security, climate pact",
    "Gunmen kill 30+, raze 1,000 houses in Plateau",
    "Gaza rain floods camps; UN sounds alarm",
    "Macron urges firms to keep hiring the young",
]

NUMBERS = [
    ("62", "killed in Papua"),
    ("25", "killed in Kyiv strikes"),
    ("5.5\u20133.5", "Sindarov leads Gukesh"),
    ("\u22126,000", "US jobs in November"),
    ("12,515", "Ebola cases"),
    ("66", "cheetahs now in India"),
]

REGIONS = [
    ("Europe", 6, (163, 22, 33)),
    ("Americas", 6, (43, 90, 140)),
    ("Asia", 7, (201, 162, 39)),
    ("Middle East", 5, (214, 110, 44)),
    ("Africa", 2, (96, 138, 76)),
    ("Oceania", 2, (64, 110, 138)),
    ("Global", 2, (107, 98, 87)),
]

DATE_CHECK = [
    "RBI hikes repo rate to 6% \u2014 4 Dec",
    "Bitcoin sinks to $52,358 \u2014 4 Dec",
    "Kyiv mall strike kills 4 \u2014 3 Dec",
    "Chess Game 8 drawn; Sindarov leads 5\u20133 \u2014 3 Dec",
    "Houthi cruise missile over Riyadh \u2014 4 Dec",
    "Min Zin moved to criminal detention \u2014 3 Dec",
]


def draw_panel(base, draw, x, y, w, h, item, num):
    scene_fn, tag, headline, deck, large = item
    scene_h = 108 if large else 68
    scene = scene_fn(w, scene_h)
    clip_paste(base, scene, (x, y, x + w, y + scene_h))
    draw.rectangle([x, y, x + w - 1, y + scene_h - 1], outline=INK, width=1)
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)
    cy = y + scene_h + 6
    tag_f = font(SANS_B, 9)
    draw.text((x + 6, cy), "%d · %s" % (num, tag), font=tag_f, fill=RED)
    cy += 15
    hl_f = font(SERIF_B, 17 if large else 13)
    hl_w = w - 12
    hl_lines = fit_lines(draw, headline, hl_f, hl_w, 2,
                         "panel %d headline" % num)
    cy = text_block(draw, x + 6, cy, hl_lines, hl_f,
                    leading=hl_f.size + 2)
    deck_f = font(SANS, 11 if large else 10)
    deck_lines = fit_lines(draw, deck, deck_f, w - 12, 2,
                           "panel %d deck" % num)
    text_block(draw, x + 6, cy + 2, deck_lines, deck_f,
               fill=(52, 48, 42), leading=deck_f.size + 3)


def draw_map(draw):
    draw.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H],
                   fill=(226, 234, 238), outline=INK, width=1)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(196, 186, 158), outline=(120, 110, 92))
    pin_f = font(SANS_B, 8)
    for i, (lon, lat, dx, dy) in enumerate(PINS, start=1):
        px, py = lonlat_to_xy(lon, lat)
        lx, ly = px + dx, py + dy
        lx = max(MAP_X + 12, min(MAP_X + MAP_W - 12, lx))
        ly = max(MAP_Y + 12, min(MAP_Y + MAP_H - 12, ly))
        draw.line([px, py, lx, ly], fill=MUTED, width=1)
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                     outline=INK)
        draw.ellipse([lx - 8, ly - 8, lx + 8, ly + 8], fill=RED,
                     outline=INK)
        tw = draw.textlength(str(i), font=pin_f)
        draw.text((lx - tw / 2, ly - 5), str(i), font=pin_f, fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead
    draw.rectangle([20, 10, W - 20, 12], fill=RULE)
    draw.rectangle([20, 14, W - 20, 15], fill=RULE)
    date_f = font(SERIF_B, 46)
    date = "Saturday 5 December 2026"
    dw = draw.textlength(date, font=date_f)
    assert dw <= W - 40, "date headline too wide"
    draw.text(((W - dw) / 2, 22), date, font=date_f, fill=INK)
    strap_f = font(SERIF_I, 15)
    strap = ("Every story below happened, or was first reported, "
             "on Saturday 5 December 2026.")
    sw = draw.textlength(strap, font=strap_f)
    draw.text(((W - sw) / 2, 78), strap, font=strap_f, fill=MUTED)

    # Number strip: 6 boxes
    strip_y, strip_h = 102, 42
    box_w = (W - 40 - 5 * 6) // 6
    num_f = font(SERIF_B, 20)
    lab_f = font(SANS, 10)
    for i, (num, lab) in enumerate(NUMBERS):
        bx = 20 + i * (box_w + 6)
        draw.rectangle([bx, strip_y, bx + box_w, strip_y + strip_h],
                       outline=INK, width=1)
        nw = draw.textlength(num, font=num_f)
        draw.text((bx + (box_w - nw) / 2, strip_y + 3), num, font=num_f,
                  fill=RED)
        lw = draw.textlength(lab, font=lab_f)
        draw.text((bx + (box_w - lw) / 2, strip_y + 27), lab, font=lab_f,
                  fill=INK)

    # Region bar: segments sum to 30 stories
    bar_y, bar_h = 156, 14
    total = sum(c for _, c, _ in REGIONS)
    assert total == 30, "region counts must sum to 30"
    bx = 20
    for name, count, col in REGIONS:
        seg = int(round((W - 40) * count / total))
        draw.rectangle([bx, bar_y, bx + seg, bar_y + bar_h], fill=col)
        bx += seg
    draw.rectangle([20, bar_y, W - 20, bar_y + bar_h], outline=INK, width=1)
    leg_f = font(SANS_B, 10)
    lx = 20
    for name, count, col in REGIONS:
        label = "%s %d" % (name, count)
        draw.rectangle([lx, 176, lx + 10, 186], fill=col, outline=INK)
        draw.text((lx + 13, 175), label, font=leg_f, fill=INK)
        lx += 13 + draw.textlength(label, font=leg_f) + 16

    # Section label
    sec_f = font(SANS_B, 12)
    draw.text((20, 196), "THE DAY IN THIRTEEN PICTURES",
              font=sec_f, fill=RED)
    draw.line([20, 214, W - 20, 214], fill=INK, width=1)

    # Large panels: 3 x 316 wide, y 222..428
    large_y, large_h = 222, 206
    for i in range(3):
        draw_panel(img, draw, 20 + i * (316 + 18), large_y, 316, large_h,
                   FEATURED[i], i + 1)

    # Small panels: 5 x 191 wide, two rows y 436..584 and 590..738
    small_w, small_h = 191, 148
    for row in range(2):
        for col in range(5):
            idx = 3 + row * 5 + col
            draw_panel(img, draw, 20 + col * (191 + 7),
                       436 + row * (148 + 6), small_w, small_h,
                       FEATURED[idx], idx + 1)

    # Bottom section label
    draw.text((20, 746), "WHERE IT HAPPENED  ·  ALSO TODAY",
              font=sec_f, fill=RED)
    draw.line([20, 762, W - 20, 762], fill=INK, width=1)
    draw_map(draw)
    # map caption
    cap_f = font(SANS, 9)
    draw.text((MAP_X, MAP_Y + MAP_H + 4),
              "Numbered pins mark the 13 pictured stories.",
              font=cap_f, fill=MUTED)

    # DATE CHECK box under the map
    dc_y = MAP_Y + MAP_H + 20
    dc_h = 84
    draw.rectangle([MAP_X, dc_y, MAP_X + MAP_W, dc_y + dc_h],
                   outline=RED, width=1)
    draw.rectangle([MAP_X, dc_y, MAP_X + MAP_W, dc_y + 16], fill=RED)
    dc_f = font(SANS_B, 10)
    draw.text((MAP_X + 6, dc_y + 2), "DATE CHECK \u2014 NOT TODAY",
              font=dc_f, fill=WHITE)
    dc_line_f = font(SANS, 10)
    ly = dc_y + 19
    for line in DATE_CHECK:
        assert draw.textlength(line, font=dc_line_f) <= MAP_W - 12, (
            "date-check line too wide: %r" % line)
        draw.text((MAP_X + 6, ly), line, font=dc_line_f, fill=INK)
        ly += 11

    # Index: 2 columns x 17 items
    idx_f = font(SANS, 11)
    col_x = [372, 692]
    col_w = 312
    for i, item in enumerate(INDEX):
        col = i // 9
        row = i % 9
        x = col_x[col]
        y = 780 + row * 22
        label = "%d. %s" % (i + 14, item)
        assert draw.textlength(label, font=idx_f) <= col_w, (
            "index item too wide: %r" % label)
        draw.text((x, y), label, font=idx_f, fill=INK)

    # Footer
    draw.line([20, 994, W - 20, 994], fill=INK, width=1)
    foot_f = font(SANS, 9)
    foot = ("Drawn in code \u00b7 Sources: Reuters, AP, AFP, Xinhua, "
            "The Japan Times, BBC, TOI, Kyodo, SCMP \u00b7 "
            "Saturday 5 December 2026 \u00b7 make.fun bounty "
            "news-image-20261205")
    fw = draw.textlength(foot, font=foot_f)
    draw.text(((W - fw) / 2, 1000), foot, font=foot_f, fill=MUTED)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "entry")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    img.save(out, "PNG", optimize=True)
    data = open(out, "rb").read()
    print("wrote %s (%d bytes) sha256=%s" % (
        out, len(data), hashlib.sha256(data).hexdigest()))
    assert len(data) <= 1048576, "entry.png over 1 MiB"
    assert img.size == (1024, 1024)


if __name__ == "__main__":
    main()
