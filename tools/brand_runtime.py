"""Aplica el branding de Zinarix Velocity a una copia del juego oficial 3.3 (zinarix-run),
sin compilar. Usa los mismos scripts de recolor/restyle sobre los archivos 3.3 (compatibles con su exe).
Uso: python -I brand_runtime.py <repo stuntrally3> <carpeta zinarix-run>
"""
import re, shutil, subprocess, sys
from pathlib import Path

repo, run = Path(sys.argv[1]), Path(sys.argv[2])
tools = Path(__file__).resolve().parent
src, dst = repo / "data", run / "data"


def copy(rel, to_rel=None):
    s, d = src / rel, dst / (to_rel or rel)
    if s.is_dir():
        shutil.copytree(s, d, dirs_exist_ok=True)
    else:
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(s, d)
    print("copiado", rel, "->", to_rel or rel)


# 1) imagenes / fuentes nuevas
for rel in ["gui/zinarix.png", "hud/Orbitron.ttf", "hud/fonts-orbitron",
            "hud/zinarix-logo.jpg", "hud/zinarix-logo-glow.png", "hud/zinarix-logo-shine.png",
            "hud/menu_cur.png"]:
    copy(rel)
# logo del menu e icono de ventana: el exe 3.3 usa los nombres originales
copy("hud/zinarix-logo.jpg", "hud/stuntrally-logo.jpg")
for icon in dst.rglob("stuntrally.png"):
    shutil.copy2(src / "gui/zinarix.png", icon)
    print("icono ->", icon.relative_to(dst))

# 2) piel azul + menu: mismos scripts, sobre los archivos de la version 3.3
py = sys.executable
subprocess.run([py, "-I", str(tools / "recolor_skin.py"), str(dst / "gui/core_blackblueskins.png")], check=True)
subprocess.run([py, "-I", str(tools / "make_menu_blade.py"), str(dst / "hud/menu_cur.png")], check=True)
subprocess.run([py, "-I", str(tools / "restyle_menu.py"), str(dst / "gui/Game_Main.layout")], check=True)

# 3) textos: copiar solo los Tag cambiados por Zinarix
for lang in ["en", "es"]:
    mine = (src / f"gui/core_language_{lang}_tag.xml").read_text(encoding="utf-8-sig")
    path = dst / f"gui/core_language_{lang}_tag.xml"
    theirs = path.read_text(encoding="utf-8-sig")
    tags = {m.group(1): m.group(0) for m in re.finditer(r'<Tag name="([^"]+)">[^<]*</Tag>', mine)
            if "Zinarix" in m.group(0)}
    n = 0
    for name, line in tags.items():
        theirs, k = re.subn(rf'<Tag name="{re.escape(name)}">[^<]*</Tag>', lambda _: line, theirs)
        n += k
    path.write_text(theirs, encoding="utf-8")
    print(f"textos {lang}: {n} cambiados")

# 4) quitar el nombre "Stunt Rally" de los textos de todos los idiomas y colecciones
subprocess.run([py, "-I", str(tools / "debrand_texts.py"), str(run)], check=True)

# 5) ejecutable y archivos sueltos con el nombre original
binr = run / "bin" / "Release"
if (binr / "StuntRally3.exe").exists():
    (binr / "StuntRally3.exe").replace(binr / "ZinarixVelocity.exe")
(binr / "ZinarixVelocity cfg.bat").write_bytes(b"ZinarixVelocity.exe cfg\r\n")
for rel in ["bin/Release/StuntRally3 cfg.bat", "bin/Release/SR-Translator.exe", "Readme.md"]:
    (run / rel).unlink(missing_ok=True)
shutil.rmtree(run / "docs", ignore_errors=True)
print("exe -> ZinarixVelocity.exe; docs y Readme de Stunt Rally quitados")
