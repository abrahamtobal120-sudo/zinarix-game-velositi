"""Recolorea las pieles MyGUI hacia negro + azul electrico (#00AEFF).
Uso: python -I recolor_skin.py <png> [<png> ...]
"""
import colorsys, sys
from PIL import Image

TARGET_H = 199 / 360.0  # azul electrico


def recolor(path):
    im = Image.open(path).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            hh, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if s > 0.22 and 0.45 < hh < 0.75:      # tonos azules -> azul electrico saturado
                hh, s, v = TARGET_H, min(1.0, s * 1.35 + 0.1), min(1.0, v * 1.08)
            elif s < 0.18:                           # grises -> mas oscuros, leve tinte azul
                v = v * 0.78
                hh, s = 0.58, min(0.25, s + 0.06)
            r2, g2, b2 = colorsys.hsv_to_rgb(hh, s, v)
            px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
    im.save(path)
    print("recoloreado", path)


for p in sys.argv[1:]:
    recolor(p)
