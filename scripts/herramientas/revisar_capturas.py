#!/usr/bin/env python3
"""Detecta capturas que en realidad son la pantalla de ingreso (sesión perdida) o están duplicadas.

Uso (desde la raíz del repo de manuales):
  python scripts/herramientas/revisar_capturas.py            # solo informa
  python scripts/herramientas/revisar_capturas.py --borrar   # borra las malas para volver a tomarlas

Después: python scripts/capturas/capturar.py   (toma de nuevo solo las que faltan)
Requiere:  pip install pillow numpy"""
import sys, pathlib, hashlib, collections
import numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parents[2]
UMBRAL = 0.05           # distancia media (0 a 1): menos de esto = pantalla de ingreso; las reales superan 0.15


def rasgos(ruta):
    return np.asarray(Image.open(ruta).convert("L").resize((96, 60)), dtype=float) / 255


refs = {p.stem: rasgos(p) for p in (pathlib.Path(__file__).parent / "referencias_login").glob("login_*.png")}
imagenes = sorted((RAIZ / "content").glob("*/img/*.png"))
malas = []
for p in imagenes:
    if p.name.startswith("gen-login-"):          # las capturas de ingreso legítimas
        continue
    f = rasgos(p)
    d = min(float(np.abs(f - r).mean()) for r in refs.values())
    if d < UMBRAL:
        malas.append(p)

hashes = collections.defaultdict(list)
for p in imagenes:
    hashes[hashlib.sha1(p.read_bytes()).hexdigest()].append(p)
repetidas = [v for v in hashes.values() if len(v) > 1 and not all(x in malas or x.name.startswith("gen-login-") for x in v)]

print(f"Imágenes revisadas: {len(imagenes)}")
print(f"Son la pantalla de ingreso (hay que repetirlas): {len(malas)}")
for p in malas:
    print("  ", p.parent.parent.name, p.name)
if repetidas:
    print("Repetidas con otra imagen (revíselas a mano):")
    for g in repetidas:
        print("  ", [f"{x.parent.parent.name}/{x.name}" for x in g])
if "--borrar" in sys.argv:
    for p in malas:
        p.unlink()
    print(f"Borradas {len(malas)}. Ahora ejecute: python scripts/capturas/capturar.py")
elif malas:
    print("Para borrarlas: python scripts/herramientas/revisar_capturas.py --borrar")
