"""Capturas de La Gaceta a 390 px (iPhone 13 Pro) y 1280 px.

Uso: python scripts/captura.py [public/] [capturas/]
Toma la portada (index.html) y la pieza titular de la última edición.
Avisa si algo se desborda horizontalmente a 390 px.
Requiere: pip install playwright (usa el Chromium del sistema si existe).
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
CHROMIUM = "/opt/pw-browsers/chromium"


def lanzar(p):
    opciones = {}
    if os.path.exists(CHROMIUM):  # binario o enlace al Chromium preinstalado
        opciones["executable_path"] = CHROMIUM
    return p.chromium.launch(**opciones)


def main(argv: list[str]) -> int:
    public = Path(argv[0]) if argv else RAIZ / "public"
    salida = Path(argv[1]) if len(argv) > 1 else RAIZ / "capturas"
    salida.mkdir(parents=True, exist_ok=True)
    index = public / "index.html"
    html = index.read_text(encoding="utf-8")
    m = re.search(r'class="titular__titulo"><a href="([^"]+)"', html)
    paginas = {"portada": index}
    if m:
        paginas["pieza"] = public / m.group(1)
    problemas = 0
    with sync_playwright() as p:
        nav = lanzar(p)
        for ancho in (360, 390, 1280):
            ctx = nav.new_context(viewport={"width": ancho, "height": 900 if ancho == 1280 else 800}, device_scale_factor=1)
            pag = ctx.new_page()
            for nombre, ruta in paginas.items():
                pag.goto(ruta.resolve().as_uri())
                pag.wait_for_load_state("networkidle")
                desborde = pag.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if desborde > 0:
                    problemas += 1
                    print(f"[!] {nombre} a {ancho}px se desborda {desborde}px")
                indice = pag.evaluate("(() => { const e = document.querySelector('.indice'); return e && e.offsetParent ? e.scrollWidth - e.clientWidth : 0; })()")
                if indice > 0:
                    problemas += 1
                    print(f"[!] el índice de {nombre} a {ancho}px no cabe: faltan {indice}px")
                archivo = salida / f"{nombre}-{ancho}.png"
                pag.screenshot(path=str(archivo), full_page=True)
                print(f"captura: {archivo}")
            ctx.close()
        nav.close()
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
