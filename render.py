#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page to entry.png.

Local build tool only: it uses Pillow and runs on this machine.
The graded entrypoint (main.py) is stdlib-only and ships the finished
entry.png bytes, so the grader never needs Pillow.

The page is a 1024x1024 newspaper front page, drawn entirely in code:
cream paper, dark-red kickers, black serif headlines, small flat
pictogram panels. No photographs or external artwork.

Every story names its news source and the date 6 December 2026, on the
page itself, so the page can be judged as a careful news editor would
judge it.

Deterministic: fixed layout, fixed fonts, fixed text, no timestamps,
so repeated runs produce byte-identical PNG output.
"""

import hashlib
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 241, 227)      # cream
INK = (26, 26, 26)           # near-black
RED = (139, 26, 26)          # dark red kickers
GREY = (90, 84, 72)          # muted grey-brown
RULE = (60, 52, 44)          # rule lines
PANEL_BG = (232, 222, 200)   # pictogram panel background
ACCENT_BLUE = (38, 70, 110)
ACCENT_GREEN = (46, 94, 58)
ACCENT_GOLD = (176, 124, 32)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif.ttf")
SERIF_BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit a pixel width, returning a list of lines."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_centered(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


def hline(draw, y, x0, x1, width=1, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- pictograms
def picto_mine(draw, x, y, w, h):
    """Desert mine headframe with a blast burst and rescue lights."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # dusk sky
    draw.rectangle([x, y, x + w, y + int(h * 0.55)], fill=(214, 196, 164))
    # sun low over the desert
    cx, cy, r = x + int(w * 0.80), y + int(h * 0.26), 15
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACCENT_GOLD)
    # desert hills
    draw.polygon([(x, y + h), (x + int(w * 0.35), y + int(h * 0.62)),
                  (x + int(w * 0.7), y + h)], fill=(196, 178, 140))
    draw.polygon([(x + int(w * 0.45), y + h),
                  (x + int(w * 0.78), y + int(h * 0.68)),
                  (x + w, y + h)], fill=(178, 158, 118))
    # mine headframe (tower with cross braces)
    bx = x + int(w * 0.30)
    base = y + h
    top = y + int(h * 0.16)
    draw.line([(bx, base), (bx + 14, top)], fill=INK, width=5)
    draw.line([(bx + 44, base), (bx + 30, top)], fill=INK, width=5)
    draw.line([(bx, top + 16), (bx + 44, top + 16)], fill=INK, width=4)
    draw.line([(bx, base - 22), (bx + 44, base - 22)], fill=INK, width=4)
    draw.line([(bx + 6, base - 22), (bx + 38, top + 16)], fill=INK, width=3)
    draw.line([(bx + 38, base - 22), (bx + 6, top + 16)], fill=INK, width=3)
    draw.rectangle([bx + 8, top - 10, bx + 36, top + 2], fill=INK)
    # blast burst above the headframe
    ex, ey = x + int(w * 0.52), y + int(h * 0.30)
    for k in range(8):
        ang = k * math.pi / 4
        dx, dy = math.cos(ang), math.sin(ang)
        draw.line([(ex, ey), (ex + dx * 30, ey + dy * 30)],
                  fill=RED, width=5)
    draw.ellipse([ex - 11, ey - 11, ex + 11, ey + 11], fill=RED)
    draw.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=ACCENT_GOLD)
    # rescue floodlight beams on the right
    lx, ly = x + w - 34, y + h - 26
    draw.line([(lx, ly), (lx + 18, ly - 34)], fill=ACCENT_GOLD, width=4)
    draw.line([(lx, ly), (lx - 2, ly - 38)], fill=ACCENT_GOLD, width=4)
    draw.ellipse([lx - 6, ly - 6, lx + 6, ly + 6], fill=ACCENT_GOLD)


def picto_podium(draw, x, y, w, h):
    """Press podium with microphones and a flag behind it."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # flag on a pole
    px = x + int(w * 0.78)
    draw.line([(px, y + 10), (px, y + h - 30)], fill=INK, width=3)
    draw.polygon([(px, y + 12), (px + 52, y + 24), (px, y + 36)],
                 fill=RED)
    draw.ellipse([px - 4, y + 6, px + 4, y + 14], fill=ACCENT_GOLD)
    # backdrop curtain
    draw.rectangle([x, y, x + int(w * 0.55), y + h], fill=(214, 196, 164))
    # podium
    cx = x + w // 2
    top = y + int(h * 0.55)
    draw.polygon([(cx - 70, top), (cx + 70, top), (cx + 58, y + h - 8),
                  (cx - 58, y + h - 8)], fill=ACCENT_BLUE)
    draw.rectangle([cx - 70, top - 8, cx + 70, top], fill=INK)
    # seal on the podium
    draw.ellipse([cx - 14, top + 16, cx + 14, top + 44], fill=(247, 241, 227),
                 outline=ACCENT_GOLD, width=3)
    draw.text((cx - 5, top + 22), "*", font=font(SANS_BOLD, 18),
              fill=ACCENT_GOLD)
    # microphones
    for mx in (cx - 26, cx + 26):
        draw.line([(mx, top - 8), (mx - 8, top - 34)], fill=INK, width=3)
        draw.ellipse([mx - 14, top - 44, mx - 2, top - 32], fill=INK)
        draw.line([(mx, top - 8), (mx + 8, top - 34)], fill=INK, width=3)
        draw.ellipse([mx + 2, top - 44, mx + 14, top - 32], fill=INK)


def picto_marbles(draw, x, y, w, h):
    """Ballot drums with marbles dropping in, Gambia's marble vote."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # sky band
    draw.rectangle([x, y, x + w, y + int(h * 0.42)], fill=(214, 196, 164))
    # sun
    draw.ellipse([x + w - 40, y + 8, x + w - 12, y + 36], fill=ACCENT_GOLD)
    # three drums
    base = y + h - 10
    drum_w = int(w * 0.24)
    for i, col in enumerate((ACCENT_BLUE, ACCENT_GREEN, RED)):
        dx = x + 18 + i * (drum_w + 14)
        top = y + int(h * 0.46)
        draw.rectangle([dx, top, dx + drum_w, base], fill=col)
        draw.ellipse([dx - 3, top - 8, dx + drum_w + 3, top + 8], fill=INK)
        draw.rectangle([dx + 6, top + 12, dx + drum_w - 6, top + 20],
                       fill=(247, 241, 227))
        # bell on the drum
        draw.polygon([(dx + drum_w // 2 - 8, top + 26),
                      (dx + drum_w // 2 + 8, top + 26),
                      (dx + drum_w // 2, top + 14)], fill=ACCENT_GOLD)
    # marbles falling into the drums
    rng = random.Random(20261206)
    for _ in range(9):
        mx = x + 20 + rng.random() * (w - 40)
        my = y + 8 + rng.random() * (h * 0.30)
        r = 6 + rng.random() * 3
        draw.ellipse([mx - r, my - r, mx + r, my + r],
                     fill=(247, 241, 227), outline=INK, width=2)


def picto_jet(draw, x, y, w, h):
    """Jet over a strait, with a parachute descending."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # sky
    draw.rectangle([x, y, x + w, y + int(h * 0.60)], fill=(186, 205, 224))
    # clouds
    for cx, cy in ((x + 30, y + 16), (x + 130, y + 30), (x + 220, y + 12)):
        draw.ellipse([cx, cy, cx + 44, cy + 14], fill=(247, 241, 227))
    # sea
    draw.rectangle([x, y + int(h * 0.60), x + w, y + h], fill=ACCENT_BLUE)
    for wy in range(3):
        yy = y + int(h * 0.68) + wy * 12
        draw.line([(x + 8, yy), (x + w - 8, yy)], fill=(120, 160, 200),
                  width=2)
    # jet silhouette
    jx, jy = x + int(w * 0.30), y + int(h * 0.30)
    draw.polygon([(jx, jy), (jx + 90, jy + 10), (jx, jy + 20)], fill=INK)
    draw.polygon([(jx + 30, jy + 2), (jx + 48, jy - 18), (jx + 58, jy + 4)],
                 fill=INK)
    draw.polygon([(jx + 62, jy + 8), (jx + 78, jy - 8), (jx + 82, jy + 10)],
                 fill=INK)
    # smoke trail
    draw.line([(jx - 6, jy + 10), (jx - 70, jy + 26)], fill=GREY, width=4)
    draw.line([(jx - 70, jy + 26), (jx - 110, jy + 44)], fill=GREY, width=3)
    # parachute on the right
    px, py = x + int(w * 0.80), y + int(h * 0.22)
    draw.pieslice([px - 30, py - 26, px + 30, py + 26], 180, 360, fill=RED)
    draw.line([(px - 28, py), (px, py + 34)], fill=INK, width=2)
    draw.line([(px + 28, py), (px, py + 34)], fill=INK, width=2)
    draw.line([(px, py - 26), (px, py + 34)], fill=INK, width=2)
    draw.ellipse([px - 8, py + 34, px + 8, py + 50], fill=INK)


def picto_conference(draw, x, y, w, h):
    """Conference hall: columns, a stage and a tricolour banner."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    # banner with saffron, white and green bands
    bx, by, bw, bh = x + int(w * 0.14), y + 12, int(w * 0.72), 26
    draw.rectangle([bx, by, bx + bw, by + bh // 3], fill=(255, 153, 51))
    draw.rectangle([bx, by + bh // 3, bx + bw, by + 2 * bh // 3],
                   fill=(247, 241, 227))
    draw.rectangle([bx, by + 2 * bh // 3, bx + bw, by + bh],
                   fill=ACCENT_GREEN)
    # stage
    base = y + h - 12
    draw.rectangle([x + 16, base - 8, x + w - 16, base], fill=INK)
    # columns
    for i in range(4):
        colx = x + 30 + i * ((w - 60) // 3)
        draw.rectangle([colx, y + 48, colx + 12, base - 8], fill=(74, 66, 56))
        draw.rectangle([colx - 3, y + 44, colx + 15, y + 48], fill=INK)
    # seated delegates: rows of heads
    for row in range(2):
        yy = base - 34 - row * 18
        for k in range(6):
            hx = x + 44 + k * ((w - 88) // 5)
            draw.ellipse([hx - 7, yy - 7, hx + 7, yy + 7], fill=INK)


def picto_chess(draw, x, y, w, h):
    """Checkerboard at left, large king piece at right."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_BG)
    n = 6
    cs = (h - 12) // n
    ox = x + 12
    oy = y + 6
    for r in range(n):
        for c in range(n):
            if (r + c) % 2 == 0:
                draw.rectangle([ox + c * cs, oy + r * cs,
                                ox + (c + 1) * cs, oy + (r + 1) * cs],
                               fill=INK)
    # small pieces on the board
    kx, ky = ox + int(1.5 * cs), oy + int(1.5 * cs)
    draw.ellipse([kx - 8, ky - 8, kx + 8, ky + 8], fill=(255, 255, 255),
                 outline=INK, width=2)
    draw.text((kx - 3, ky - 6), "+", font=font(SANS_BOLD, 11), fill=INK)
    px, py = ox + int(4.5 * cs), oy + int(4.5 * cs)
    draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=INK)
    # large king piece on the right
    bx, by = x + w - 62, y + h // 2
    draw.ellipse([bx - 28, by - 28, bx + 28, by + 28],
                 fill=(255, 255, 255), outline=INK, width=3)
    draw.text((bx - 10, by - 20), "+", font=font(SANS_BOLD, 30), fill=INK)
    draw.rectangle([bx - 22, by + 12, bx + 22, by + 18], fill=INK)


def picto_henna(draw, x, y, w, h):
    """Henna mandala: concentric paisley rings and dots on a warm panel."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 214, 160))
    cx, cy = x + w // 2, y + h // 2
    # concentric rings
    for r, col in ((44, RED), (36, ACCENT_GOLD), (28, RED), (18, ACCENT_GREEN)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    # petals around the ring
    for k in range(8):
        ang = k * math.pi / 4
        px = cx + int(math.cos(ang) * 56)
        py = cy + int(math.sin(ang) * 56)
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=ACCENT_GOLD,
                     outline=RED, width=1)
    # corner paisley dots
    rng = random.Random(20261206)
    for _ in range(16):
        sx = x + 8 + rng.random() * (w - 16)
        sy = y + 6 + rng.random() * (h - 12)
        if abs(sx - cx) < 66 and abs(sy - cy) < 66:
            continue
        r = 2 + rng.random() * 3
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=RED)


# ------------------------------------------------------------------- stories
LEAD = {
    "kicker": "PAKISTAN",
    "headline": "Eight Dead as Gunmen Seize Hostages at Reko Diq Mine",
    "standfirst": ("Militants storm Barrick's copper-gold camp in Balochistan; "
                   "troops rescue 950 people, but about two dozen workers "
                   "are still held."),
    "source": "CNN",
    "picto": picto_mine,
}

CARDS = [
    {
        "kicker": "UNITED STATES",
        "headline": "Trump Names Waltz as Press Secretary",
        "standfirst": ("The UN ambassador takes the White House podium "
                       "from 1 January 2027."),
        "source": "CNN",
        "picto": picto_podium,
    },
    {
        "kicker": "AFRICA",
        "headline": "Gambia Counts Votes After Marble-Ballot Poll",
        "standfirst": ("Over a million voters cast marbles in drums; "
                       "results are due tonight."),
        "source": "Reuters",
        "picto": picto_marbles,
    },
    {
        "kicker": "MIDDLE EAST",
        "headline": "US Fighter Jet Downed Over Strait of Hormuz",
        "standfirst": ("The pilot is rescued after the jet goes down in "
                       "the tense strait."),
        "source": "Associated Press",
        "picto": picto_jet,
    },
    {
        "kicker": "INDIA",
        "headline": "Modi Joins Police Chiefs' Conference",
        "standfirst": ("The prime minister joins top police officers at "
                       "the 61st DGP conference."),
        "source": "The Daily Jagran",
        "picto": picto_conference,
    },
    {
        "kicker": "SPORT",
        "headline": "Gukesh Holds Sindarov in Game Eight",
        "standfirst": ("The world champion holds Sindarov to a draw in "
                       "game eight."),
        "source": "The Daily Jagran",
        "picto": picto_chess,
    },
    {
        "kicker": "CULTURE",
        "headline": "Henna Joins UNESCO Heritage List",
        "standfirst": ("Henna is recognised as Intangible Cultural "
                       "Heritage; India's total hits 17."),
        "source": "The Daily Jagran",
        "picto": picto_henna,
    },
]

TICKER = ("INDONESIA UNVEILS $194BN INVESTMENT PIPELINE IN BALI  •  "
          "KL RAHUL NAMED INDIA'S ODI VICE-CAPTAIN  •  SPICEJET FLIGHTS IN "
          "DOUBT AMID CASH CRUNCH  •  CHINA TUNNEL FIRE KILLS 26 IN "
          "GUANGDONG  •  INDIA 52ND IN FIRST GLOBAL GOVERNANCE INDEX  •  ")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 34  # side margin
    rx = W - mx

    # ---- top strip ------------------------------------------------------
    hline(d, 22, mx, rx, 1)
    draw_centered(d, 26, "No. 1  •  ONE DAY, ONE PAGE  •  PRICE: FREE",
                  font(SANS, 13), GREY)
    # ---- masthead -------------------------------------------------------
    draw_centered(d, 46, "THE WORLD IN ONE PAGE",
                  font(SERIF_BOLD, 56), INK)
    draw_centered(d, 122, "SUNDAY, 6 DECEMBER 2026",
                  font(SANS_BOLD, 20), RED)
    draw_centered(d, 146, "SIX STORIES, EACH SOURCED AND DATED  •  ALL TIMES UTC",
                  font(SANS, 12), GREY)
    hline(d, 168, mx, rx, 3)
    hline(d, 173, mx, rx, 1)

    # ---- lead story -----------------------------------------------------
    ly = 186
    pic_x, pic_y, pic_w, pic_h = 656, ly + 4, rx - 656, 216
    d.rectangle([pic_x - 1, pic_y - 1, pic_x + pic_w + 1, pic_y + pic_h + 1],
                outline=RULE, width=1)
    LEAD["picto"](d, pic_x, pic_y, pic_w, pic_h)

    tx = mx
    tw = 600
    d.text((tx, ly), "LEAD STORY  —  " + LEAD["kicker"],
           font=font(SANS_BOLD, 14), fill=RED)
    head_lines = wrap(d, LEAD["headline"], font(SERIF_BOLD, 34), tw)
    hy = ly + 24
    for line in head_lines:
        d.text((tx, hy), line, font=font(SERIF_BOLD, 34), fill=INK)
        hy += 42
    stand_lines = wrap(d, LEAD["standfirst"], font(SANS, 17), tw)
    sy = hy + 6
    for line in stand_lines:
        d.text((tx, sy), line, font=font(SANS, 17), fill=(52, 48, 40))
        sy += 23
    # lead source line
    d.text((tx, sy + 4),
           "Source: %s  —  6 December 2026" % LEAD["source"],
           font=font(SANS_BOLD, 13), fill=RED)

    hline(d, 416, mx, rx, 2)

    # ---- story grid -----------------------------------------------------
    cols = 3
    gap = 16
    cw = (W - 2 * mx - (cols - 1) * gap) // cols
    rows_y = [430, 684]
    card_h = 250
    pic_h = 96
    for i, card in enumerate(CARDS):
        row, col = divmod(i, cols)
        cx = mx + col * (cw + gap)
        cy = rows_y[row]
        # pictogram
        d.rectangle([cx, cy, cx + cw, cy + pic_h], outline=RULE, width=1)
        card["picto"](d, cx + 1, cy + 1, cw - 2, pic_h - 2)
        ty = cy + pic_h + 10
        d.text((cx, ty), card["kicker"], font=font(SANS_BOLD, 13), fill=RED)
        head = wrap(d, card["headline"], font(SERIF_BOLD, 21), cw)
        if len(head) > 2:
            raise ValueError("headline too long: %r" % card["headline"])
        hy = ty + 20
        for line in head[:2]:
            d.text((cx, hy), line, font=font(SERIF_BOLD, 21), fill=INK)
            hy += 26
        stand = wrap(d, card["standfirst"], font(SANS, 14), cw)
        if len(stand) > 2:
            raise ValueError("standfirst too long: %r" % card["standfirst"])
        sy = hy + 4
        for line in stand[:2]:
            d.text((cx, sy), line, font=font(SANS, 14), fill=(52, 48, 40))
            sy += 19
        # source + date line on every card
        d.text((cx, sy + 2),
               "Source: %s — 6 Dec 2026" % card["source"],
               font=font(SANS_BOLD, 11), fill=RED)
        if col < cols - 1:
            d.line([(cx + cw + gap // 2, cy), (cx + cw + gap // 2, cy + card_h)],
                   fill=(200, 190, 168), width=1)

    # ---- bottom ticker --------------------------------------------------
    ty0 = 948
    d.rectangle([0, ty0, W, ty0 + 44], fill=INK)
    ticker_font = font(SANS_BOLD, 15)
    text_w = d.textlength(TICKER, font=ticker_font)
    reps = int(W / text_w) + 2
    full = TICKER * reps
    d.text((8, ty0 + 13), full, font=ticker_font, fill=(247, 241, 227))
    draw_centered(d, 998, "All stories as reported on Sunday, 6 December 2026",
                  font(SANS, 11), GREY)

    img.save(OUT, format="PNG", optimize=True)
    data = open(OUT, "rb").read()
    print("wrote %s (%d bytes, sha256 %s)"
          % (OUT, len(data), hashlib.sha256(data).hexdigest()))
    return data


if __name__ == "__main__":
    render()
