#!/usr/bin/env python3
"""Render entry.png for '3 December 2026 in One Image'.

Build-time script only. Draws a 1024x1024 newspaper front page from scratch
with Pillow: no downloaded images, no network, no fonts beyond the system
DejaVu/Liberation families. Run: python3 render.py  (writes entry.png next
to this file).
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (26, 26, 26)
PAPER = (246, 241, 231)
RED = (179, 35, 27)
GREY = (96, 92, 84)
RULE = (26, 26, 26)
PANEL_BG = (255, 253, 247)
SEA = (31, 93, 126)
GOLD = (184, 134, 11)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, text, x, y, color=RED):
    f = font(SANS_BOLD, 15)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 22


def headline(draw, text, fnt, x, y, max_w, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.12)
    lines = wrap(draw, text, fnt, max_w)
    return draw_lines(draw, lines, fnt, x, y, INK, leading)


def body(draw, text, fnt, x, y, max_w, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.35)
    lines = wrap(draw, text, fnt, max_w)
    return draw_lines(draw, lines, fnt, x, y, INK, leading)


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


# ---------------------------------------------------------------- icons

def draw_blast(draw, cx, cy, r, fill=(217, 92, 28), core=(255, 196, 66)):
    """Starburst explosion with smoke puffs (lead story)."""
    import math

    for k in range(12):
        a = math.pi * 2 * k / 12 + 0.26
        a2 = a + 0.35
        r_out = r * (1.25 if k % 2 == 0 else 0.85)
        pts = [
            (cx + math.cos(a) * r * 0.45, cy + math.sin(a) * r * 0.45),
            (cx + math.cos(a + 0.12) * r_out, cy + math.sin(a + 0.12) * r_out),
            (cx + math.cos(a2) * r * 0.45, cy + math.sin(a2) * r * 0.45),
        ]
        draw.polygon(pts, fill=fill)
    draw.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55],
                 fill=core)
    # smoke puffs
    for (sx, sy, sr) in [(cx - r * 1.15, cy - r * 0.75, r * 0.34),
                         (cx + r * 1.05, cy - r * 0.95, r * 0.28),
                         (cx - r * 0.55, cy - r * 1.15, r * 0.24)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 116, 108))


def draw_skyline(draw, x0, y_base, x1, color=(60, 60, 60)):
    """Simple city skyline silhouette."""
    heights = [46, 78, 58, 96, 64, 110, 70, 52, 88, 60]
    n = len(heights)
    step = (x1 - x0) / n
    for i, hgt in enumerate(heights):
        bx0 = x0 + i * step + 2
        bx1 = x0 + (i + 1) * step - 2
        draw.rectangle([bx0, y_base - hgt, bx1, y_base], fill=color)
        # tiny lit windows
        for wy in range(int(y_base - hgt + 8), int(y_base - 8), 16):
            draw.rectangle([bx0 + 4, wy, bx0 + 8, wy + 6], fill=(255, 196, 66))


def draw_waves(draw, x0, y0, x1, y1, color=SEA):
    """Stylised sea waves with a small capsized boat."""
    import math

    for row, yy in enumerate(range(y0 + 8, y1 - 4, 18)):
        phase = row * 1.3
        pts = []
        for xx in range(x0, x1 + 1, 8):
            pts.append((xx, yy + 4 * math.sin((xx - x0) / 28.0 + phase)))
        for i in range(len(pts) - 1):
            draw.line([pts[i], pts[i + 1]], fill=color, width=3)
    # capsized hull (upside-down arc) and mast
    cx = (x0 + x1) // 2
    cy = y0 + 24
    draw.pieslice([cx - 48, cy - 26, cx + 48, cy + 26], 180, 360, fill=(139, 69, 19))
    draw.line([(cx, cy - 22), (cx + 22, cy - 56)], fill=(90, 60, 30), width=4)
    draw.polygon([(cx + 3, cy - 54), (cx + 26, cy - 42), (cx + 3, cy - 32)],
                 fill=(200, 60, 50))
    # floating debris
    draw.ellipse([cx - 62, cy + 34, cx - 54, cy + 42], fill=(139, 69, 19))
    draw.ellipse([cx + 56, cy + 44, cx + 64, cy + 52], fill=(139, 69, 19))


def draw_train(draw, x0, y0, x1, y1):
    """Armoured train front view with two flags."""
    # track
    ty = y1 - 14
    draw.line([(x0, ty), (x1, ty)], fill=INK, width=4)
    for tx in range(x0 + 6, x1 - 4, 18):
        draw.line([(tx, ty), (tx + 8, ty + 10)], fill=INK, width=3)
    # locomotive body
    bx0, bx1 = x0 + 14, x1 - 14
    by0, by1 = y0 + 22, ty - 4
    draw.rectangle([bx0, by0, bx1, by1], fill=(44, 62, 80))
    draw.rectangle([bx0 + 10, by0 + 10, bx1 - 10, by0 + 34], fill=(210, 225, 235))
    draw.line([(bx0 + 10, by0 + 34), (bx1 - 10, by0 + 34)], fill=INK, width=2)
    # windows
    for wx in range(bx0 + 16, bx1 - 20, 34):
        draw.rectangle([wx, by0 + 44, wx + 22, by0 + 62], fill=(255, 196, 66))
    # headlight
    draw.ellipse([bx1 - 34, by1 - 22, bx1 - 14, by1 - 2], fill=(255, 220, 120))
    # two small flags on top
    for fx, fcol in [(bx0 + 24, (206, 17, 38)), (bx0 + 62, (206, 17, 38))]:
        draw.line([(fx, by0 - 26), (fx, by0)], fill=INK, width=3)
        draw.polygon([(fx, by0 - 26), (fx + 26, by0 - 19), (fx, by0 - 12)],
                     fill=fcol)


def draw_candle(draw, cx, cy, h=64):
    """Memorial candle with flame."""
    # flame
    draw.ellipse([cx - 9, cy - h - 26, cx + 9, cy - h - 6], fill=(255, 170, 40))
    draw.ellipse([cx - 5, cy - h - 18, cx + 5, cy - h - 6], fill=(255, 220, 120))
    # candle body
    draw.rectangle([cx - 14, cy - h, cx + 14, cy + 6], fill=(245, 240, 225),
                   outline=INK, width=2)
    draw.rectangle([cx - 22, cy + 6, cx + 22, cy + 14], fill=(120, 110, 95))
    # small flower
    for px, py in [(cx - 34, cy - 8), (cx + 34, cy - 2)]:
        for dx, dy in [(0, -6), (6, 0), (0, 6), (-6, 0)]:
            draw.ellipse([px + dx - 4, py + dy - 4, px + dx + 4, py + dy + 4],
                         fill=(180, 60, 90))
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 120))


def draw_tanker(draw, x0, y0, x1, y1):
    """Oil tanker at sea with a boarding helicopter above."""
    # sea
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(31, 93, 126))
    for wx in range(x0 + 6, x1 - 6, 26):
        draw.arc([wx, y1 - 34, wx + 18, y1 - 18], 180, 360, fill=(255, 255, 255),
                 width=2)
    # hull
    hx0, hx1 = x0 + 10, x1 - 10
    hy = y1 - 44
    draw.polygon([(hx0, hy), (hx1, hy), (hx1 - 16, y1 - 26), (hx0 + 16, y1 - 26)],
                 fill=(139, 35, 35))
    draw.rectangle([hx0 + 8, hy - 22, hx1 - 8, hy], fill=(60, 60, 60))
    draw.rectangle([hx0 + 30, hy - 38, hx0 + 62, hy - 22], fill=(245, 240, 225),
                   outline=INK, width=2)
    # containers (kept inside the hull)
    for i, col in enumerate([(206, 120, 40), (40, 120, 90), (180, 60, 60)]):
        cx0 = hx0 + 56 + i * 22
        draw.rectangle([cx0, hy - 20, cx0 + 18, hy], fill=col, outline=INK, width=1)
    # helicopter with rope and a fast-roping figure above
    hcx, hcy = (x0 + x1) // 2 + 30, y0 + 18
    draw.ellipse([hcx - 22, hcy - 8, hcx + 22, hcy + 10], fill=(50, 50, 55))
    draw.line([(hcx - 34, hcy - 6), (hcx + 34, hcy - 6)], fill=INK, width=3)
    draw.line([(hcx, hcy + 10), (hcx, hcy + 36)], fill=INK, width=3)
    draw.ellipse([hcx - 6, hcy + 36, hcx + 6, hcy + 48], fill=INK)
    draw.line([(hcx, hcy + 48), (hcx, hcy + 58)], fill=INK, width=3)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    y = 30
    f_small = font(SANS_BOLD, 17)
    tag = "T H E   W O R L D   I N   O N E   I M A G E"
    tw = d.textlength(tag, font=f_small)
    d.text(((W - tw) / 2, y), tag, font=f_small, fill=RED)
    y += 30
    f_date = font(SERIF, 66)
    date = "3 DECEMBER 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, y), date, font=f_date, fill=INK)
    y += 82
    f_sub = font(SANS, 18)
    sub = "THURSDAY  ·  FIVE STORIES THAT DEFINED THE DAY"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, y), sub, font=f_sub, fill=GREY)
    y += 32
    rule(d, MARGIN, y, W - MARGIN, 4)
    rule(d, MARGIN, y + 7, W - MARGIN, 1)
    y += 18

    # --- lead story: Kyiv ---
    lead_h = 252
    lead = (MARGIN, y, W - MARGIN, y + lead_h)
    d.rectangle(lead, fill=PANEL_BG, outline=INK, width=2)
    lx, ly = lead[0] + 22, lead[1] + 16
    text_w = 560
    ly = kicker(d, "Ukraine — War  ·  3 Dec", lx, ly)
    ly = headline(d, "KYIV UNDER FIRE", font(SERIF, 46), lx, ly, text_w)
    ly += 6
    body(d, "Russian drones struck Kyiv's historic centre all day, "
            "killing 25 people across Ukraine. The German embassy "
            "was damaged and the UK ambassador's residence hit.",
         font(SANS, 19), lx, ly, text_w)
    # graphic: skyline + blast, right side
    gx0 = lead[0] + 610
    gx1 = lead[2] - 18
    gy_base = lead[3] - 18
    draw_skyline(d, gx0, gy_base, gx1)
    draw_blast(d, (gx0 + gx1) // 2, gy_base - 120, 46)
    y = lead[3] + 16

    # --- 2x2 grid ---
    grid_top = y
    cell_w = (W - 2 * MARGIN - 16) // 2
    cell_h = 228
    panels = [
        dict(kicker="Mauritania — Tragedy  ·  3 Dec",
             head="224 DEAD OFF MAURITANIA",
             body="A migrant boat from Senegal capsized near "
                  "Nouadhibou. The confirmed death toll rose to "
                  "224, with many still missing.",
             draw="waves"),
        dict(kicker="China — Diplomacy  ·  3 Dec",
             head="KIM HEADS HOME",
             body="Kim Jong Un ends his first state visit to "
                  "China in 44 years, pledging closer ties with "
                  "Xi Jinping before returning to Pyongyang.",
             draw="train"),
        dict(kicker="South Africa — Crime  ·  2 Dec",
             head="122 BODIES IN CAPE TOWN",
             body="Police confirm 122 bodies found in a funeral "
                  "fraud probe — families were given wood ash "
                  "instead of their loved ones' remains.",
             draw="candle"),
        dict(kicker="Arabian Sea — Sanctions  ·  2 Dec",
             head="EU BOARDS SHADOW TANKER",
             body="EU naval forces board the sanctioned tanker "
                  "Soufia 1 in a first for Operation Atalanta — "
                  "and find it sailing without any flag.",
             draw="tanker"),
    ]
    for idx, p in enumerate(panels):
        col = idx % 2
        row = idx // 2
        x0 = MARGIN + col * (cell_w + 16)
        y0 = grid_top + row * (cell_h + 16)
        x1 = x0 + cell_w
        y1 = y0 + cell_h
        d.rectangle([x0, y0, x1, y1], fill=PANEL_BG, outline=INK, width=2)
        px, py = x0 + 18, y0 + 14
        # icon strip on the right of the text block
        icon_w = 150
        text_w2 = cell_w - 36 - icon_w
        py = kicker(d, p["kicker"], px, py)
        py = headline(d, p["head"], font(SERIF, 27), px, py, text_w2, leading=32)
        py += 4
        body(d, p["body"], font(SANS, 16), px, py, text_w2, leading=22)
        ix0 = x1 - icon_w - 10
        ix1 = x1 - 10
        iy0 = y0 + 52
        iy1 = y1 - 14
        if p["draw"] == "waves":
            draw_waves(d, ix0, iy0, ix1, iy1)
        elif p["draw"] == "train":
            draw_train(d, ix0, iy0, ix1, iy1)
        elif p["draw"] == "candle":
            draw_candle(d, (ix0 + ix1) // 2, (iy0 + iy1) // 2 + 20)
        elif p["draw"] == "tanker":
            draw_tanker(d, ix0, iy0, ix1, iy1)

    # --- footer ---
    fy = grid_top + 2 * cell_h + 16 + 12
    rule(d, MARGIN, fy, W - MARGIN, 2)
    fy += 9
    f_foot = font(SANS, 14)
    foot = ("Sources: BBC News · Reuters · IOM / UN News · EUNAVFOR Operation "
            "ATALANTA · CSIS — 3 December 2026")
    tw = d.textlength(foot, font=f_foot)
    d.text(((W - tw) / 2, fy), foot, font=f_foot, fill=GREY)
    fy += 22
    f_tag = font(SERIF, 16)
    tagline = "Five stories. One day. The world, in a single frame."
    tw = d.textlength(tagline, font=f_tag)
    d.text(((W - tw) / 2, fy), tagline, font=f_tag, fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
