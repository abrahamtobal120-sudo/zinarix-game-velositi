# ZINARIX VELOCITY

Juego de carreras para Windows basado en [Stunt Rally 3](https://github.com/stuntrally/stuntrally3) (GPLv3),
con identidad visual propia en negro y azul eléctrico (`#00AEFF`).

## Descarga

Ve a **[Releases](../../releases)** y descarga **todos** los archivos de la versión
(`ZinarixVelocity-1.1.0-instalador.exe` y sus dos `.bin`) en la misma carpeta, y ejecuta el `.exe`.
Se instala solo para tu usuario, sin permisos de administrador.

## Novedades de la versión 1.1

- El juego ya no muestra el nombre "Stunt Rally": textos en los 15 idiomas, pistas de ayuda,
  escuela de manejo, colecciones de gemas y enlace web ahora dicen Zinarix Velocity
  (se conserva solo la atribución obligatoria por la GPL).
- Ejecutable renombrado a `ZinarixVelocity.exe`; se quitaron la documentación y el Readme de Stunt Rally
  de la carpeta del juego y la herramienta de traducción.
- Código: título de ventana, ayuda de línea de comandos, enlaces de los botones (web, código fuente)
  y nombre del ejecutable en CMake cambiados a Zinarix Velocity (`patches/stuntrally3-zinarix.patch`).
- El instalador actualiza encima de la 1.0 y borra los archivos viejos.

## Qué trae la versión 1.0

Cambios de Zinarix Velocity:
- Logotipo e icono propios (fuente Orbitron, SIL OFL 1.1).
- Piel de interfaz negra y azul eléctrico.
- Menú principal rediseñado: barras inclinadas tipo "blade" con acento luminoso, colores unificados,
  ventanas más opacas y título "ZINARIX VELOCITY".
- Textos en español e inglés con la marca Zinarix Velocity.
- Instalador de Windows por usuario (sin admin), con el runtime de Visual C++ incluido.

Lo que ya trae Stunt Rally 3.3 y se conserva: más de 200 pistas, carreras contra la IA,
campeonatos, desafíos, colecciones, pantalla dividida, repeticiones y fantasmas, editor de pistas,
cámaras interior y exterior, teclado/mando/volante, lluvia y nieve, materiales PBS y reflejos,
y 8 niveles de calidad gráfica.

## Código fuente

Este repositorio contiene **los cambios de Zinarix Velocity** sobre Stunt Rally 3:

| Carpeta | Contenido |
|---|---|
| `patches/stuntrally3-zinarix.patch` | Cambios al código y datos de stuntrally3 (aplicar con `git apply` sobre el commit `bc5e519` de stuntrally3) |
| `assets/` | Logotipo, icono y fuente Orbitron con su licencia |
| `tools/` | Scripts que quitan el nombre original de los textos (`debrand_texts.py`), generan el logo, recolorean la interfaz, rediseñan el menú y aplican la marca; script de compilación sin admin (MSVC portátil + Conan) |
| `installer/` | Script de Inno Setup del instalador |

El ejecutable del instalador es el de Stunt Rally 3.3 sin modificar (solo renombrado) (su código fuente:
https://github.com/stuntrally/stuntrally3, versión 3.3); los cambios de esta versión están en los datos
(`tools/brand_runtime.py` los aplica sobre una copia de Stunt Rally 3.3).

### Generar el instalador

1. Copia una instalación de Stunt Rally 3.3 a una carpeta `zinarix-run` junto a este repositorio.
2. `python -I tools/brand_runtime.py <ruta a stuntrally3 con el patch aplicado> zinarix-run`
3. Copia `ZINARIX-LEEME.txt` y `assets/gui/zinarix.ico` (a `zinarix-run/data/gui/`), y
   `msvcp140.dll`, `vcruntime140.dll`, `vcruntime140_1.dll` a `zinarix-run/bin/Release/`.
4. `ISCC.exe installer/zinarix-installer.iss`

## Licencias

- Código: GNU GPL v3 (`LICENSE`), igual que Stunt Rally 3. © Crystal Hammer y colaboradores de Stunt Rally.
- Fuente Orbitron: SIL Open Font License 1.1 (`assets/hud/fonts-orbitron/OFL.txt`).
- Pistas, vehículos y demás datos: los de Stunt Rally 3, con las licencias de
  [docs/data.md](https://github.com/stuntrally/stuntrally3/blob/main/docs/data.md).
  Según esa documentación, algunos sonidos de motor y algunos cielos no tienen una licencia libre clara.

Zinarix Velocity no está afiliado ni respaldado por los autores de Stunt Rally.
