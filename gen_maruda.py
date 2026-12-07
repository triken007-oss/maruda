#!/usr/bin/env python3
"""Generuje maruda.png — prosty, milly szop (512x512, przezroczysty)."""
from PIL import Image, ImageDraw

S = 512
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

GRAY = (154, 163, 173, 255)
GRAY_D = (120, 129, 139, 255)
DARK = (43, 47, 54, 255)
MASK = (30, 33, 38, 255)
PINK = (232, 160, 168, 255)
WHITE = (253, 253, 253, 255)
CREAM = (230, 230, 235, 255)

cx = S // 2

# --- ogon: pierscienie w lok ---
# krzywa ogona: od dołu prawej, wygięcie w gore
pts = [(400, 430), (470, 400), (492, 330), (470, 260), (430, 210)]
# grubosc maleje ku koncowi
for i in range(len(pts) - 1):
    t = i / (len(pts) - 1)
    w = int(34 - t * 16)
    col = GRAY if (i // 1) % 2 == 0 else DARK
    d.line([pts[i], pts[i + 1]], fill=col, width=w)
# zaokraglenie konca
ex, ey = pts[-1]
d.ellipse([ex - 14, ey - 14, ex + 14, ey + 14], fill=DARK)
# koncowka ogona jasna
sx, sy = pts[0]
d.ellipse([sx - 16, sy - 16, sx + 16, sy + 16], fill=GRAY_D)

# --- tulow ---
d.ellipse([170, 250, 430, 480], fill=GRAY)
# brzuszek
d.ellipse([210, 320, 390, 470], fill=CREAM)
# tyl przednich lap
d.ellipse([215, 400, 265, 460], fill=GRAY_D)
d.ellipse([315, 400, 365, 460], fill=GRAY_D)
# stopy
d.ellipse([205, 445, 280, 500], fill=DARK)
d.ellipse([310, 445, 385, 500], fill=DARK)

# --- glowa ---
d.ellipse([156, 90, 356, 300], fill=GRAY)
# uszy (za glowa)
d.polygon([(175, 130), (150, 40), (240, 95)], fill=GRAY_D)
d.polygon([(337, 130), (362, 40), (272, 95)], fill=GRAY_D)
d.polygon([(185, 115), (172, 60), (222, 95)], fill=PINK)
d.polygon([(327, 115), (340, 60), (290, 95)], fill=PINK)

# maska na oczach
d.rounded_rectangle([185, 150, 330, 205], radius=28, fill=MASK)
# oczy (w masce)
d.ellipse([205, 163, 233, 191], fill=WHITE)
d.ellipse([280, 163, 308, 191], fill=WHITE)
d.ellipse([214, 170, 226, 184], fill=DARK)
d.ellipse([289, 170, 301, 184], fill=DARK)
# nos + pyszczek
d.ellipse([240, 215, 272, 245], fill=DARK)
d.polygon([(256, 245), (238, 272), (274, 272)], fill=DARK)
# usmiech
d.arc([220, 250, 292, 300], start=20, end=160, fill=DARK, width=6)

# --- czubek glowy jaśniejszy ---
d.ellipse([190, 105, 322, 185], fill=(170, 179, 189, 255))

img.save("maruda.png")
print("zapisano maruda.png", img.size)
