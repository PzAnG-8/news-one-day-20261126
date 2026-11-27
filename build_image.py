#!/usr/bin/env python3
"""Draw the one-image summary of 26 November 2026 world news.

Newspaper front-page layout, 1024x1024, PIL only.
Stories (all reported on Thu 26 Nov 2026, cross-checked in several outlets):
- Hong Kong: mourners mark 1 year since the Tai Po / Wang Fuk Court fire (168 dead)
- Cairo, Egypt: fuel tanker crash fire kills 31
- Bangkok, Thailand: oil depot blast, residents told to evacuate
- Indonesia: illegal gold mine flood, 13 dead, 13 trapped
- Washington: US unveils new tariffs of up to 20% on China, the EU and 12 others
- North Korea: Kim Jong Un shows warheads, vows bigger nuclear arsenal
- Space: US regulators clear SpaceX plan for 1 million data-centre satellites
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (247, 243, 233)
INK = (24, 24, 28)
RED = (178, 34, 34)
DARKRED = (120, 22, 22)
GREY = (90, 90, 96)
PANEL = (255, 253, 247)
LINE = (24, 24, 28)


def f(path, size):
    return ImageFont.truetype(path, size)


def text_c(d, cx, y, s, font, fill=INK):
    d.text((cx, y), s, font=font, fill=fill, anchor="ma")


def wrap(d, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(d, box, place, head, body, icon):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=10, fill=PANEL, outline=LINE, width=3)
    d.text((x0 + 18, y0 + 10), place, font=f(BOLD, 24), fill=RED)
    icon(d, x0 + 52, y0 + 82)
    lines = wrap(d, head, f(BOLD, 28), x1 - x0 - 128)
    y = y0 + 44
    for ln in lines:
        d.text((x0 + 112, y), ln, font=f(BOLD, 28), fill=INK)
        y += 34
    by = y0 + 120
    for ln in wrap(d, body, f(REG, 24), x1 - x0 - 36):
        d.text((x0 + 18, by), ln, font=f(REG, 24), fill=(52, 52, 58))
        by += 29


def flame(d, cx, cy, s=1.0, col=(232, 119, 34)):
    d.polygon([(cx, cy - 34 * s), (cx + 20 * s, cy + 6 * s), (cx + 13 * s, cy + 30 * s),
               (cx - 13 * s, cy + 30 * s), (cx - 20 * s, cy + 6 * s)], fill=col)
    d.polygon([(cx, cy - 8 * s), (cx + 10 * s, cy + 14 * s), (cx + 6 * s, cy + 28 * s),
               (cx - 6 * s, cy + 28 * s), (cx - 10 * s, cy + 14 * s)], fill=(250, 199, 80))


def icon_tanker(d, cx, cy):
    d.rounded_rectangle([cx - 34, cy - 16, cx + 22, cy + 12], radius=12, fill=(110, 110, 118))
    d.rectangle([cx + 22, cy - 6, cx + 36, cy + 12], fill=(70, 70, 76))
    for wx in (cx - 20, cx + 14, cx + 28):
        d.ellipse([wx - 7, cy + 10, wx + 7, cy + 24], fill=INK)
    flame(d, cx - 2, cy - 26, 0.5)


def icon_depot(d, cx, cy):
    d.rectangle([cx - 32, cy - 8, cx + 6, cy + 22], fill=(150, 120, 70))
    d.rectangle([cx + 12, cy - 20, cx + 34, cy + 22], fill=(110, 110, 118))
    d.rectangle([cx + 19, cy - 30, cx + 27, cy - 20], fill=(70, 70, 76))
    for i in range(3):
        d.ellipse([cx + 2 + i * 10, cy - 44 - i * 6, cx + 16 + i * 10, cy - 32 - i * 6], fill=(120, 120, 126))


def icon_mine(d, cx, cy):
    d.polygon([(cx - 36, cy + 24), (cx - 10, cy - 18), (cx + 8, cy + 24)], fill=(96, 78, 52))
    d.polygon([(cx - 6, cy + 24), (cx + 16, cy - 8), (cx + 36, cy + 24)], fill=(120, 98, 64))
    d.arc([cx - 16, cy - 34, cx + 22, cy + 4], 200, 340, fill=(250, 199, 80), width=6)
    d.line([cx + 16, cy - 26, cx + 30, cy - 38], fill=(250, 199, 80), width=6)
    d.line([cx - 12, cy - 28, cx - 24, cy - 40], fill=(250, 199, 80), width=6)


def icon_tariff(d, cx, cy):
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(176, 141, 32), width=6)
    text_c(d, cx, cy - 24, "%", f(BOLD, 44), (176, 141, 32))
    d.line([cx + 18, cy - 38, cx + 38, cy - 38], fill=RED, width=6)
    d.polygon([(cx + 38, cy - 46), (cx + 38, cy - 30), (cx + 52, cy - 38)], fill=RED)


def icon_missile(d, cx, cy):
    d.polygon([(cx - 8, cy - 32), (cx + 8, cy - 32), (cx + 8, cy + 6), (cx - 8, cy + 6)], fill=(90, 90, 98))
    d.polygon([(cx - 8, cy - 32), (cx + 8, cy - 32), (cx, cy - 44)], fill=RED)
    d.polygon([(cx - 8, cy + 6), (cx - 22, cy + 20), (cx - 8, cy + 20)], fill=(90, 90, 98))
    d.polygon([(cx + 8, cy + 6), (cx + 22, cy + 20), (cx + 8, cy + 20)], fill=(90, 90, 98))
    flame(d, cx, cy + 24, 0.4)


def icon_satellite(d, cx, cy):
    d.rectangle([cx - 10, cy - 12, cx + 10, cy + 14], fill=(90, 110, 160))
    d.rectangle([cx - 40, cy - 8, cx - 14, cy + 8], fill=(64, 84, 140))
    d.rectangle([cx + 14, cy - 8, cx + 40, cy + 8], fill=(64, 84, 140))
    for gx in (-34, -24, 20, 30):
        d.line([gx + cx, cy - 8, gx + cx, cy + 8], fill=(140, 160, 200), width=2)
    d.line([cx, cy + 14, cx, cy + 22], fill=INK, width=3)
    d.arc([cx - 12, cy + 14, cx + 12, cy + 34], 20, 160, fill=RED, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    text_c(d, W // 2, 26, "THE WORLD IN ONE DAY", f(SERIF, 40))
    d.line([36, 84, W - 36, 84], fill=INK, width=5)
    text_c(d, W // 2, 96, "THURSDAY 26 NOVEMBER 2026", f(BOLD, 47), RED)
    d.line([36, 162, W - 36, 162], fill=INK, width=3)

    # hero: Hong Kong anniversary
    hx0, hy0, hx1, hy1 = 36, 172, W - 36, 416
    d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=12, fill=(38, 40, 52), outline=LINE, width=3)
    # towers silhouette: subtle dark shapes; lit windows only in the ground band
    for i, (tx, th) in enumerate([(70, 54), (130, 68), (196, 60), (262, 76), (330, 58)]):
        d.rectangle([hx0 + tx, hy1 - 78 - th, hx0 + tx + 46, hy1 - 78], fill=(30, 31, 40))
    d.rectangle([hx0, hy1 - 78, hx1, hy1], fill=(24, 25, 33))
    # flowers row
    for i in range(14):
        fx = hx0 + 40 + i * 66
        d.ellipse([fx, hy1 - 62, fx + 16, hy1 - 46], fill=(245, 245, 248))
        d.ellipse([fx + 18, hy1 - 56, fx + 30, hy1 - 44], fill=(232, 180, 190))
        d.line([fx + 8, hy1 - 46, fx + 8, hy1 - 26], fill=(90, 150, 90), width=3)
    d.text((hx0 + 24, hy0 + 16), "HONG KONG", font=f(BOLD, 27), fill=(255, 190, 90))
    text_c(d, W // 2, hy0 + 48, "A CITY REMEMBERS ITS DEAD", f(BOLD, 44), (250, 248, 240))
    text_c(d, W // 2, hy0 + 104,
           "Mourners lay flowers on the first anniversary of the Tai Po fire,",
           f(REG, 27), (226, 226, 232))
    text_c(d, W // 2, hy0 + 138,
           "which killed 168 people at Wang Fuk Court.",
           f(REG, 27), (226, 226, 232))

    # six panels, 2 columns x 3 rows
    gx, gy = 36, 432
    pw, ph = 468, 188
    gap = 12
    panels = [
        ("CAIRO, EGYPT", "Tanker fire kills 31",
         "Fuel tanker crashes on a busy highway; 21 more injured", icon_tanker),
        ("BANGKOK, THAILAND", "Oil depot blast: area evacuated",
         "Explosion and fire at a major oil facility; several hurt", icon_depot),
        ("INDONESIA", "Mine flood: 13 dead, 13 trapped",
         "Rescuers search an illegal gold mine after flooding", icon_mine),
        ("WASHINGTON, USA", "US unveils tariffs up to 20%",
         "New duties named on China, the EU and 12 other nations", icon_tariff),
        ("NORTH KOREA", "Kim shows off warheads",
         "Kim Jong Un pledges a bigger nuclear arsenal", icon_missile),
        ("SPACE", "1,000,000 satellites approved",
         "US regulators clear SpaceX plan for data centres in orbit", icon_satellite),
    ]
    for i, (place, head, body, icon) in enumerate(panels):
        x0 = gx + (i % 2) * (pw + gap)
        y0 = gy + (i // 2) * (ph + gap)
        panel(d, (x0, y0, x0 + pw, y0 + ph), place, head, body, icon)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
