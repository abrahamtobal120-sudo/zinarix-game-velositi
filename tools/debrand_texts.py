"""Quita el nombre "Stunt Rally" de los textos que ve el jugador (todos los idiomas y colecciones).
Conserva la atribucion (Hint-25text dice "basado en Stunt Rally 3", exigido por la GPL)
y los textos tecnicos del editor que hablan de datos de Stunt Rally 2.x (PathOldSR).
Uso: python -I debrand_texts.py <carpeta raiz con data/ y config/>
"""
import re, sys
from pathlib import Path

root = Path(sys.argv[1])
URL = "https://github.com/abrahamtobal120-sudo/zinarix-game-velositi"
NAME = "Zinarix Velocity"
CREDIT = {
    "es": "Zinarix Velocity es software libre y de código abierto (GPLv3), basado en Stunt Rally 3 de Crystal Hammer y colaboradores.",
    "": "Zinarix Velocity is Free Libre Open Source Software (GPLv3), based on Stunt Rally 3 by Crystal Hammer and contributors.",
}
KEEP = {"PathOldSR", "Hint-25text"}


def fix_lang(path):
    lang = path.name[len("core_language_"):-len("_tag.xml")]
    txt = path.read_text(encoding="utf-8-sig")
    n = 0

    def tag(m):
        nonlocal n
        name, body = m.group(1), m.group(2)
        new = body
        if name == "PageURL":
            new = URL
        elif name == "Hint-25text":
            new = CREDIT.get(lang, CREDIT[""]) if "Zinarix" not in body else body
        elif name not in KEEP:
            new = re.sub(r"Stunt Rally( 3)?", NAME, body)
        if new != body:
            n += 1
        return f'<Tag name="{name}">{new}</Tag>'

    txt = re.sub(r'<Tag name="([^"]+)">([^<]*)</Tag>', tag, txt)
    path.write_text(txt, encoding="utf-8")
    print(f"{path.name}: {n} textos")


for p in sorted((root / "data" / "gui").glob("core_language_*_tag.xml")):
    fix_lang(p)

# colecciones de gemas sobre la pista con forma de logo
col = root / "config" / "collections.xml"
if col.exists():
    t = col.read_text(encoding="utf-8-sig")
    t2 = re.sub(r"(#[0-9A-F]{6})Stunt Rally (one|more|hard|extreme)", r"\1Logo \2", t)
    t2 = t2.replace("on Stunt Rally logo track", "on the logo track")
    t2 = t2.replace("Hard Stunt Rally track collection", "Hard logo track collection")
    t2 = t2.replace("Extreme Stunt Rally track collection", "Extreme logo track collection")
    col.write_text(t2, encoding="utf-8")
    print("collections.xml:", "cambiado" if t2 != t else "sin cambios")
