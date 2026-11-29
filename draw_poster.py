#!/usr/bin/env python3
"""Draw entry.png for make.fun's "Sum up 29 November's world news in one image".

The day's defining story: Spain votes in a snap general election on Sunday
29 November 2026. Prime Minister Pedro Sanchez dissolved parliament early
under pressure from a housing crisis. The final polls (40dB / El Pais) put
the conservative PP just ahead of Sanchez's PSOE, with the far-right Vox
third -- a PP+Vox bloc projected at about 187 of 350 seats, past the 176
needed to govern, which would put the far right in a national government
for the first time since 1975.

The poster is drawn programmatically with PIL: headline, the three parties'
final poll numbers as bars, and the three seat numbers that decide the
night. Run:  python3 draw_poster.py   (writes entry.png next to this file)
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 64
RIGHT = W - MARGIN

BG_TOP = (10, 22, 40)
BG_BOTTOM = (18, 38, 66)
INK = (240, 244, 250)
MUTED = (168, 182, 201)
FAINT = (110, 128, 155)
CARD = (22, 46, 78)
CARD_EDGE = (52, 84, 128)
GOLD = (245, 197, 66)

FONT_DIR = "/usr/share/fonts/truetype/noto"
F_BLACK = f"{FONT_DIR}/NotoSans-ExtraBold.ttf"
F_BOLD = f"{FONT_DIR}/NotoSans-Bold.ttf"
F_SEMI = f"{FONT_DIR}/NotoSans-SemiBold.ttf"
F_REG = f"{FONT_DIR}/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    box = draw.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def right_text(draw, x_right, y, s, f, fill):
    draw.text((x_right - text_w(draw, s, f), y), s, font=f, fill=fill)


def center_text(draw, cx, y, s, f, fill):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


def background():
    img = Image.new("RGB", (W, H), BG_TOP)
    px = img.load()
    for y in range(H):
        t = y / H
        px_row = tuple(int(BG_TOP[i] + (BG_BOTTOM[i] - BG_TOP[i]) * t) for i in range(3))
        for x in range(W):
            px[x, y] = px_row
    return img


def main():
    img = background()
    d = ImageDraw.Draw(img)

    # --- header -------------------------------------------------------------
    d.text((MARGIN, 52), "SUNDAY · 29 NOVEMBER 2026", font=font(F_SEMI, 27), fill=GOLD)
    right_text(d, RIGHT, 52, "WORLD NEWS IN ONE IMAGE", font(F_SEMI, 27), FAINT)

    d.text((MARGIN, 96), "SPAIN VOTES", font=font(F_BLACK, 118), fill=INK)
    d.text((MARGIN, 240), "Snap election: a housing crisis forces Sánchez",
           font=font(F_REG, 31), fill=MUTED)
    d.text((MARGIN, 282), "to dissolve parliament and call voters back early",
           font=font(F_REG, 31), fill=MUTED)

    d.line([(MARGIN, 348), (RIGHT, 348)], fill=CARD_EDGE, width=2)

    # --- poll bars ----------------------------------------------------------
    d.text((MARGIN, 372), "FINAL POLLS — SHARE OF VOTE", font=font(F_BOLD, 29), fill=INK)
    right_text(d, RIGHT, 372, "40dB / EL PAÍS", font(F_SEMI, 29), FAINT)

    parties = [
        ("PP", "People's Party", 31.8, "~127-136 seats projected", (46, 127, 194)),
        ("PSOE", "Socialists — Sánchez", 30.9, "~116-127 seats projected", (210, 59, 59)),
        ("VOX", "Far right", 17.3, "~51-61 seats projected", (77, 163, 68)),
    ]
    bar_area = RIGHT - MARGIN          # full width available to a 35% bar
    scale = bar_area / 35.0
    y = 436
    for short, name, pct, seats, color in parties:
        d.text((MARGIN, y), short, font=font(F_BOLD, 36), fill=INK)
        name_x = MARGIN + text_w(d, short, font(F_BOLD, 36)) + 18
        d.text((name_x, y + 7), name, font=font(F_REG, 27), fill=MUTED)
        right_text(d, RIGHT, y, f"{pct:.1f}%", font(F_BOLD, 36), INK)
        bar_y = y + 48
        d.rounded_rectangle([MARGIN, bar_y, MARGIN + pct * scale, bar_y + 38],
                            radius=8, fill=color)
        d.text((MARGIN, bar_y + 46), seats, font=font(F_SEMI, 23), fill=FAINT)
        y += 118

    d.line([(MARGIN, 800), (RIGHT, 800)], fill=CARD_EDGE, width=2)

    # --- the three numbers that decide the night ----------------------------
    stats = [
        ("350", "SEATS IN CONGRESS"),
        ("176", "NEEDED TO GOVERN"),
        ("187", "PP + VOX BLOC (EST.)"),
    ]
    card_w = (RIGHT - MARGIN - 2 * 24) // 3
    card_y0, card_y1 = 824, 946
    for i, (num, label) in enumerate(stats):
        x0 = MARGIN + i * (card_w + 24)
        x1 = x0 + card_w
        d.rounded_rectangle([x0, card_y0, x1, card_y1], radius=14,
                            fill=CARD, outline=CARD_EDGE, width=2)
        cx = (x0 + x1) / 2
        center_text(d, cx, card_y0 + 14, num, font(F_BLACK, 62), GOLD if i == 2 else INK)
        center_text(d, cx, card_y0 + 88, label, font(F_SEMI, 20), MUTED)

    center_text(d, W / 2, 968,
                "Far right could enter a national government for the first time since 1975",
                font(F_SEMI, 23), MUTED)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
