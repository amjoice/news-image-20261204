#!/usr/bin/env python3
"""Render entry.png: 'The World Today — Friday 4 December 2026' (v2).

A newspaper front page summing up the world news of Friday 4 December
2026 in six illustrated panels plus a ticker of further headlines.
Drawn with Pillow at build time only; the submitted program (main.py)
is stdlib-only and copies the pre-rendered PNG.

Stories (reported 4 December 2026):
 1. Russia strikes Kyiv for a third day; shopping centre hit.
 2. Nvidia chief Jensen Huang faces a U.S. Senate grilling.
 3. UN: strongest El Nino ever recorded, to peak December-January.
 4. Kim Jong Un ends his China state visit after meeting Xi Jinping.
 5. India's Rajya Sabha passes Delimitation and Women's Reservation
    Bills, 177 votes to 65.
 6. Nepal declares 5,366 dead from the August floods.
Ticker: Gaza camps flooded by winter rain; Norway moves to axe the
Nobel Peace Prize committee chief; Gukesh draws Game 7 of the World
Chess Championship; UN famine warning for the Horn of Africa.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

INK = (18, 18, 22)
PAPER = (250, 248, 243)
RED = (178, 24, 24)
NAVY = (16, 42, 84)
TEAL = (8, 110, 110)
GOLD = (160, 100, 8)
ORANGE = (190, 80, 15)
GREEN = (18, 120, 55)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, fill):
    draw.rounded_rectangle(box, radius=14, fill=fill, outline=INK, width=3)


def story(draw, box, fill, icon, kicker, kcol, title, sub):
    """One panel: icon at top-left, kicker/title/sub stacked below it,
    all sized to fit inside the box."""
    panel(draw, box, fill)
    x0, y0, x1, y1 = box
    pad = 18
    icon(draw, x0 + pad, y0 + pad, 84)
    tx = x0 + pad
    ty = y0 + pad + 96
    max_w = (x1 - x0) - 2 * pad
    draw.text((tx, ty), kicker, font=font(BOLD, 20), fill=kcol)
    ty += 27
    for ln in wrap(draw, title, font(BOLD, 30), max_w):
        draw.text((tx, ty), ln, font=font(BOLD, 30), fill=INK)
        ty += 35
    ty += 3
    for ln in wrap(draw, sub, font(REG, 20), max_w):
        draw.text((tx, ty), ln, font=font(REG, 20), fill=(45, 45, 52))
        ty += 25


def icon_building(draw, x, y, s):
    draw.rectangle([x, y + s * 0.35, x + s * 0.45, y + s], fill=NAVY)
    draw.rectangle([x + s * 0.55, y + s * 0.15, x + s, y + s], fill=(30, 60, 110))
    for bx, by in [(0.1, 0.5), (0.25, 0.65), (0.65, 0.35), (0.8, 0.55), (0.65, 0.7)]:
        draw.rectangle([x + s * bx, y + s * by, x + s * bx + 11, y + s * by + 13], fill=(255, 220, 120))
    cx, cy = x + s * 0.5, y + s * 0.18
    for dx, dy in [(-32, 0), (32, 0), (0, -28), (-22, -20), (22, -20), (-25, 17), (25, 17)]:
        draw.line([cx, cy, cx + dx, cy + dy], fill=RED, width=8)
    draw.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=(245, 130, 20), outline=RED, width=4)


def icon_chip(draw, x, y, s):
    draw.rounded_rectangle([x + s * 0.15, y + s * 0.15, x + s * 0.85, y + s * 0.85], radius=10, fill=(20, 20, 24))
    draw.rounded_rectangle([x + s * 0.32, y + s * 0.32, x + s * 0.68, y + s * 0.68], radius=6, fill=(40, 180, 90))
    for i in range(4):
        p = x + s * (0.25 + i * 0.17)
        draw.line([p, y + s * 0.15, p, y], fill=INK, width=7)
        draw.line([p, y + s * 0.85, p, y + s], fill=INK, width=7)
        q = y + s * (0.25 + i * 0.17)
        draw.line([x + s * 0.15, q, x, q], fill=INK, width=7)
        draw.line([x + s * 0.85, q, x + s, q], fill=INK, width=7)


def icon_wave(draw, x, y, s):
    draw.ellipse([x + s * 0.62, y, x + s, y + s * 0.38], fill=(245, 170, 20), outline=GOLD, width=4)
    for r in range(3):
        yy = y + s * (0.45 + r * 0.18)
        pts = [(x + s * i / 40, yy + 9 * math.sin(i / 40 * 6.28 * 2 + r)) for i in range(41)]
        draw.line(pts, fill=TEAL, width=8)


def icon_flags(draw, x, y, s):
    draw.line([x + s * 0.3, y + s, x + s * 0.3, y], fill=INK, width=7)
    draw.line([x + s * 0.7, y + s, x + s * 0.7, y], fill=INK, width=7)
    draw.rectangle([x + s * 0.3, y, x + s * 0.62, y + s * 0.34], fill=(200, 30, 30))
    draw.rectangle([x + s * 0.7, y, x + s, y + s * 0.34], fill=(30, 60, 170))
    draw.ellipse([x + s * 0.41, y + s * 0.6, x + s * 0.59, y + s * 0.78], fill=GOLD, outline=INK, width=3)


def icon_dome(draw, x, y, s):
    draw.pieslice([x + s * 0.15, y, x + s * 0.85, y + s * 0.7], 180, 360, fill=ORANGE, outline=INK, width=3)
    draw.rectangle([x, y + s * 0.42, x + s, y + s * 0.55], fill=INK)
    for i in range(5):
        cx = x + s * (0.08 + i * 0.21)
        draw.rectangle([cx, y + s * 0.55, cx + s * 0.09, y + s * 0.92], fill=(120, 120, 128))
    draw.rectangle([x, y + s * 0.92, x + s, y + s], fill=INK)


def icon_mountain(draw, x, y, s):
    draw.polygon([(x, y + s * 0.75), (x + s * 0.4, y + s * 0.1), (x + s * 0.75, y + s * 0.75)], fill=(100, 110, 125), outline=INK)
    draw.polygon([(x + s * 0.32, y + s * 0.28), (x + s * 0.4, y + s * 0.1), (x + s * 0.48, y + s * 0.28)], fill=(255, 255, 255))
    draw.polygon([(x + s * 0.5, y + s * 0.75), (x + s * 0.78, y + s * 0.3), (x + s, y + s * 0.75)], fill=(80, 90, 105), outline=INK)
    for r in range(2):
        yy = y + s * (0.82 + r * 0.1)
        draw.line([x, yy, x + s, yy], fill=(30, 110, 190), width=8)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 140], fill=INK)
    d.text((W // 2, 12), "THE WORLD TODAY", font=font(SERIF_B, 58), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 84), "FRIDAY 4 DECEMBER 2026", font=font(BOLD, 38), fill=(255, 210, 60), anchor="ma")

    # Lead story: full width, icon left, text right
    panel(d, [24, 156, 1000, 318], (255, 238, 232))
    icon_building(d, 44, 178, 118)
    tx, ty = 186, 174
    d.text((tx, ty), "EUROPE  •  WAR IN UKRAINE", font=font(BOLD, 21), fill=RED)
    ty += 29
    for ln in wrap(d, "KYIV UNDER FIRE — THIRD DAY OF STRIKES", font(BOLD, 34), 790):
        d.text((tx, ty), ln, font=font(BOLD, 34), fill=INK)
        ty += 39
    for ln in wrap(d, "Russian missiles hit the capital again; a shopping centre is struck.", font(REG, 21), 790):
        d.text((tx, ty), ln, font=font(REG, 21), fill=(45, 45, 52))
        ty += 26

    # Row 1
    story(d, [24, 334, 496, 580], (235, 248, 238), icon_chip,
          "USA  •  TECH & POLITICS", GREEN, "NVIDIA CHIEF GRILLED IN SENATE",
          "Jensen Huang faces lawmakers.")
    story(d, [512, 334, 1000, 580], (232, 244, 250), icon_wave,
          "CLIMATE  •  UNITED NATIONS", TEAL, "STRONGEST EL NIÑO EVER RECORDED",
          "UN warns it peaks Dec–Jan.")

    # Row 2
    story(d, [24, 596, 496, 842], (250, 244, 226), icon_flags,
          "ASIA  •  DIPLOMACY", GOLD, "KIM ENDS CHINA VISIT, MEETS XI",
          "Tours Tianjin, then heads home.")
    story(d, [512, 596, 1000, 842], (252, 240, 228), icon_dome,
          "INDIA  •  PARLIAMENT", ORANGE, "DELIMITATION & WOMEN'S BILLS PASS",
          "Rajya Sabha votes 177 to 65.")

    # Nepal band: full width, icon left, text right
    panel(d, [24, 858, 1000, 958], (238, 240, 246))
    icon_mountain(d, 44, 870, 76)
    tx, ty = 140, 868
    d.text((tx, ty), "NEPAL  •  DISASTER", font=font(BOLD, 20), fill=NAVY)
    ty += 27
    d.text((tx, ty), "5,366 DECLARED DEAD IN AUGUST FLOODS", font=font(BOLD, 29), fill=INK)
    ty += 36
    d.text((tx, ty), "Families of the missing get closure as the final toll is confirmed.", font=font(REG, 20), fill=(45, 45, 52))

    # Ticker: bottom strip
    d.rectangle([0, 972, W, H], fill=NAVY)
    tick = "ALSO TODAY: Gaza camps flooded  •  Nobel chief faces axe  •  Gukesh draws Game 7"
    d.text((W // 2, 984), tick, font=font(BOLD, 20), fill=(255, 255, 255), anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
