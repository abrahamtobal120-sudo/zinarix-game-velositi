"""Zinarix Velocity: genera hud/menu_cur.png (barra de cada opcion del menu principal)
con estilo "blade": paralelogramo inclinado, franja de acento a la izquierda,
relleno degradado que se desvanece a la derecha y filos de luz arriba/abajo.
El layout tinta la imagen con su Colour (azul #00AEFF), por eso se dibuja en
blanco/gris y la forma la da el canal alfa. Original, sin recursos de terceros.
Uso: python -I make_menu_blade.py <salida menu_cur.png>
"""
import sys
from PIL import Image, ImageDraw, ImageFilter

W, H, S = 512, 32, 4          # tamano final y supersampling
w, h = W * S, H * S
SLANT = 10 * S                # inclinacion del paralelogramo


def para(d, x0, x1, y0, y1, fill):
    k = SLANT * (y1 - y0) / h
    d.polygon([(x0 + k, y0), (x1 + k, y0), (x1, y1), (x0, y1)], fill=fill)


img = Image.new("RGBA", (w, h), (0, 0, 0, 0))

# relleno: degradado horizontal (fuerte a la izquierda, se desvanece)
fill = Image.new("L", (w, h), 0)
fd = ImageDraw.Draw(fill)
for x in range(w):
    t = x / w
    a = int(205 * (1 - t) ** 1.6 + 35)
    fd.line([(x, 0), (x, h)], fill=a)
mask = Image.new("L", (w, h), 0)
para(ImageDraw.Draw(mask), 0, w - SLANT - 2 * S, 2 * S, h - 2 * S, 255)
from PIL import ImageChops
alpha = ImageChops.multiply(fill, mask)
body = Image.new("RGBA", (w, h), (150, 165, 180, 0))
body.putalpha(alpha)
img.alpha_composite(body)

# filos de luz arriba y abajo (se desvanecen a la derecha)
edge = Image.new("RGBA", (w, h), (0, 0, 0, 0))
ed = ImageDraw.Draw(edge)
for x in range(0, w, S):
    a = int(255 * max(0.0, 1 - x / (w * 0.85)))
    ed.rectangle([x + SLANT, 2 * S, x + SLANT + S, 3 * S], fill=(255, 255, 255, a))
    ed.rectangle([x, h - 3 * S, x + S, h - 2 * S], fill=(255, 255, 255, a // 2))
img.alpha_composite(edge)

# franja de acento a la izquierda (blanca: queda azul brillante al tintar) + brillo
glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
para(ImageDraw.Draw(glow), 2 * S, 9 * S, 0, h, (255, 255, 255, 255))
img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(5 * S)))
img.alpha_composite(glow)

img.resize((W, H), Image.LANCZOS).save(sys.argv[1])
print("menu blade ->", sys.argv[1])
