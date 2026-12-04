"""Genera los recursos de marca de ZINARIX VELOCITY (originales).
Fuente: Orbitron (SIL OFL 1.1), ver data/hud/fonts-orbitron/OFL.txt
Uso: python -I make_logo.py <ruta stuntrally3>
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

ROOT = sys.argv[1]
HUD = os.path.join(ROOT, "data", "hud")
GUI = os.path.join(ROOT, "data", "gui")
FONT = os.path.join(HUD, "fonts-orbitron", "Orbitron-wght.ttf")

BLUE = (0, 174, 255)
CYAN = (110, 220, 255)
W, H = 1892, 645


def font(size, weight):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def spaced_text(draw, xy, text, fnt, fill, spacing):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


def spaced_width(draw, text, fnt, spacing):
    return sum(draw.textlength(c, font=fnt) for c in text) + spacing * (len(text) - 1)


def background():
    bg = Image.new("RGB", (W, H), (4, 6, 11))
    px = bg.load()
    # vineta radial azul muy oscura
    cx, cy = W * 0.5, H * 0.46
    for y in range(H):
        for x in range(0, W, 2):
            d = math.hypot((x - cx) / W, (y - cy) / H)
            k = max(0.0, 1.0 - d * 1.9)
            c = (int(4 + 6 * k), int(8 + 26 * k), int(14 + 52 * k))
            px[x, y] = c
            if x + 1 < W:
                px[x + 1, y] = c
    d = ImageDraw.Draw(bg)
    # lineas de velocidad diagonales
    for i in range(46):
        x0 = (i * 97) % (W + 400) - 200
        y0 = (i * 53) % H
        ln = 120 + (i * 37) % 360
        a = 18 + (i * 11) % 40
        d.line([(x0, y0), (x0 + ln, y0 - ln * 0.08)], fill=(0, a, a * 2), width=2)
    # rejilla de suelo en perspectiva
    hy = int(H * 0.80)
    for i in range(-24, 25):
        d.line([(W / 2 + i * 18, hy), (W / 2 + i * 170, H)], fill=(0, 40, 70), width=1)
    for j in range(7):
        y = hy + int((H - hy) * (j / 7) ** 1.7)
        d.line([(0, y), (W, y)], fill=(0, 36, 64), width=1)
    return bg


def text_layer():
    """Devuelve (mascara del texto principal, mascara del subtitulo) en L."""
    m1 = Image.new("L", (W, H), 0)
    m2 = Image.new("L", (W, H), 0)
    d1, d2 = ImageDraw.Draw(m1), ImageDraw.Draw(m2)
    f1 = font(250, 900)
    f2 = font(92, 700)
    t1, t2 = "ZINARIX", "VELOCITY"
    s1, s2 = 14, 44
    w1 = spaced_width(d1, t1, f1, s1)
    w2 = spaced_width(d2, t2, f2, s2)
    y1 = 70
    spaced_text(d1, ((W - w1) / 2, y1), t1, f1, 255, s1)
    spaced_text(d2, ((W - w2) / 2, 372), t2, f2, 255, s2)
    # inclinacion "itálica" de velocidad
    sh = (1, -0.14, 0.14 * H * 0.5, 0, 1, 0)
    m1 = m1.transform((W, H), Image.AFFINE, sh, Image.BICUBIC)
    m2 = m2.transform((W, H), Image.AFFINE, sh, Image.BICUBIC)
    return m1, m2


def accents():
    a = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(a)
    y = 352
    # barras de acento a los lados del subtitulo
    d.polygon([(150, y), (560, y), (548, y + 8), (138, y + 8)], fill=255)
    d.polygon([(W - 560, y), (W - 150, y), (W - 162, y + 8), (W - 572, y + 8)], fill=255)
    # chevrons
    for k in range(3):
        x = 300 + k * 46
        d.polygon([(x, 520), (x + 26, 520), (x + 56, 548), (x + 26, 576), (x, 576), (x + 30, 548)], fill=255 - k * 60)
        x = W - 356 - k * 46
        d.polygon([(x + 56, 520), (x + 30, 520), (x, 548), (x + 30, 576), (x + 56, 576), (x + 26, 548)], fill=255 - k * 60)
    return a


def colorize(mask, rgb):
    layer = Image.new("RGB", (W, H), rgb)
    return layer, mask


def main():
    bg = background()
    m1, m2 = text_layer()
    acc = accents()

    # brillo exterior (glow) azul
    glow_mask = ImageChops.lighter(ImageChops.lighter(m1, m2), acc)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    for radius, gain in ((40, 0.9), (16, 1.1), (5, 1.2)):
        g = glow_mask.filter(ImageFilter.GaussianBlur(radius)).point(lambda v, k=gain: min(255, int(v * k)))
        glow = ImageChops.add(glow, Image.merge("RGB", [g.point(lambda v: 0), g.point(lambda v: int(v * 0.68)), g]))

    out = ImageChops.add(bg, glow)
    # relleno del texto principal: degradado blanco -> cian
    grad = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        t = min(1.0, max(0.0, (y - 70) / 300))
        gd.line([(0, y), (W, y)], fill=(int(255 - 120 * t), int(255 - 40 * t), 255))
    out.paste(grad, (0, 0), m1)
    out.paste(Image.new("RGB", (W, H), BLUE), (0, 0), m2)
    out.paste(Image.new("RGB", (W, H), CYAN), (0, 0), acc)
    # linea especular fina sobre las letras
    spec = m1.filter(ImageFilter.FIND_EDGES).point(lambda v: 120 if v > 60 else 0)
    out.paste(Image.new("RGB", (W, H), (255, 255, 255)), (0, 0), spec)

    out.save(os.path.join(HUD, "zinarix-logo.jpg"), quality=93)

    # capa de brillo para animar (pulso) - RGBA
    pulse = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = glow_mask.filter(ImageFilter.GaussianBlur(22)).point(lambda v: min(255, int(v * 1.6)))
    pulse = Image.merge("RGBA", [a.point(lambda v: 40), a.point(lambda v: 190), a.point(lambda v: 255), a])
    pulse.save(os.path.join(HUD, "zinarix-logo-glow.png"))

    # destello que recorre el logo (sweep) - franja diagonal blanca con alpha
    sw = Image.new("L", (256, H), 0)
    sd = ImageDraw.Draw(sw)
    for x in range(256):
        v = int(255 * math.exp(-((x - 128) / 38.0) ** 2))
        sd.line([(x, 0), (x, H)], fill=v)
    sw = sw.transform((256, H), Image.AFFINE, (1, -0.14, 0.14 * H * 0.5, 0, 1, 0), Image.BICUBIC)
    Image.merge("RGBA", [sw.point(lambda v: 255)] * 3 + [sw.point(lambda v: int(v * 0.55))]).save(
        os.path.join(HUD, "zinarix-logo-shine.png"))

    # icono 256x256: "ZV"
    ic = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    d = ImageDraw.Draw(ic)
    d.rounded_rectangle([6, 6, 250, 250], radius=46, fill=(6, 10, 18, 255), outline=BLUE + (255,), width=8)
    f = font(124, 900)
    tw = d.textlength("ZV", font=f)
    m = Image.new("L", (256, 256), 0)
    ImageDraw.Draw(m).text(((256 - tw) / 2, 52), "ZV", font=f, fill=255)
    g = m.filter(ImageFilter.GaussianBlur(9))
    ic.paste(Image.new("RGBA", (256, 256), BLUE + (255,)), (0, 0), g)
    ic.paste(Image.new("RGBA", (256, 256), (235, 248, 255, 255)), (0, 0), m)
    ic.save(os.path.join(GUI, "zinarix.png"))
    ic.save(os.path.join(ROOT, "dist", "zinarix.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print("ok")


if __name__ == "__main__":
    main()
