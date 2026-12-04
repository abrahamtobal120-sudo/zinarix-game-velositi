"""Zinarix Velocity: restyle main menu windows in Game_Main.layout
to a unified black + electric blue (#00AEFF) look.
Usage: python restyle_menu.py <path to Game_Main.layout>
Idempotent: re-running produces the same result.
"""
import re, sys

BLUE   = "0.0 0.68 1.0"    # #00AEFF  panels / buttons
BLUE2  = "0.25 0.8 1.0"    # brighter accent (highlighted entries)
TEXT   = "0.85 0.96 1.0"   # near-white blue text
BACK   = "0.55 0.65 0.75"  # muted for "< Back"
WIN_ALPHA = "0.88"

ACCENT = ("NewGame", "Career", "SingleRace")   # captions drawn brighter

path = sys.argv[1]
src = open(path, encoding="utf-8-sig", newline="").read()

# split into top-level widget blocks per main window
out, pos = [], 0
for m in re.finditer(r'(<Widget type="Window"[^>]*name="(MainMenuWnd|MainSetupWnd|MainGamesWnd)">)(.*?)(\n\t</Widget>)', src, re.S):
    out.append(src[pos:m.start()])
    head, body, tail = m.group(1), m.group(3), m.group(4)
    # window alpha (first Alpha property belongs to the window)
    body = re.sub(r'(<Property key="Alpha" value=")[\d.]+("/>)', r'\g<1>' + WIN_ALPHA + r'\2', body, count=1)

    def widget(w):
        t = w.group(0)
        name = re.search(r'name="([^"]+)"', t.split("\n")[0])
        cap = re.search(r'key="Caption" value="([^"]*)"', t)
        cap = cap.group(1) if cap else ""
        n = name.group(1) if name else ""
        if not re.match(r'(Pan|Btn)(Menu|Setup|Games)\d|BtnTrackEditor|btnGameInfo', n):
            return t
        back = "BackMenu" in cap
        col = BACK if back else (BLUE2 if any(a in cap for a in ACCENT) else BLUE)
        txt = BACK if back else TEXT
        t = re.sub(r'(key="Colour" value=")[^"]*', r'\g<1>' + col, t)
        t = re.sub(r'(key="TextColour" value=")[^"]*', r'\g<1>' + txt, t)
        if n.startswith("Btn") and 'key="TextColour"' not in t and 'key="Colour"' in t:
            t = re.sub(r'(\s*)(<Property key="Colour"[^>]*/>)', r'\1\2\1<Property key="TextColour" value="' + txt + '"/>', t, count=1)
        # drop inline MyGUI colour codes in captions (#RRGGBB)
        t = re.sub(r'(key="Caption" value=")#[0-9A-Fa-f]{6}', r'\1', t)
        return t

    body = re.sub(r'<Widget type="(?:ImageBox|Button)"[^>]*>.*?</Widget>', widget, body, flags=re.S)
    out.append(head + body + tail)
    pos = m.end()
out.append(src[pos:])
res = "".join(out)
# titulo de la ventana del menu principal
res = res.replace('value="Stunt Rally #{GameVersion}"', 'value="ZINARIX VELOCITY"')
open(path, "w", encoding="utf-8-sig", newline="").write(res)
print("restyled", path)
