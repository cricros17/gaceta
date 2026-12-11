"""Gráficos SVG propios de La Gaceta.

- minigrafico(serie, tendencia): línea de tendencia para la franja de datos.
- grafico(spec): gráfico simple (barras o líneas) para las notas de Economía.

CLI: python -m gaceta.graficos spec.json salida.svg
     spec = {"tipo": "barras"|"lineas", "titulo", "fuente", "unidad",
             "etiquetas": [...], "valores": [...]}
"""
from __future__ import annotations

import json
import sys
from html import escape
from pathlib import Path

from markupsafe import Markup

# Paleta (ver site/ESTILO-VISUAL.md)
TINTA = "#1B2430"
CARDENILLO = "#1F6F5F"
COBRE = "#A9562B"
BAJA = "#B03A2E"
GRIS = "#5E6670"
NIEBLA = "#DDE3DC"
PAPEL = "#FAFAF7"

COLOR_TENDENCIA = {"sube": CARDENILLO, "baja": BAJA, "plana": GRIS}


def _num(v: float, dec: int = 1) -> str:
    s = f"{abs(v):,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-" if v < 0 else "") + s


def minigrafico(serie, tendencia: str = "plana") -> Markup:
    if not serie or len(serie) < 2:
        return Markup("")
    w, h, pad = 64, 22, 2
    lo, hi = min(serie), max(serie)
    rango = (hi - lo) or 1
    n = len(serie) - 1
    pts = []
    for i, v in enumerate(serie):
        x = pad + (w - 2 * pad) * i / n
        y = h - pad - (h - 2 * pad) * ((v - lo) / rango if hi != lo else 0.5)
        pts.append(f"{x:.1f},{y:.1f}")
    color = COLOR_TENDENCIA.get(tendencia, GRIS)
    return Markup(
        f'<svg class="minigrafico" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none" '
        f'aria-hidden="true" focusable="false">'
        f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="1.6" '
        f'stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
    )


def grafico(spec: dict) -> str:
    """Gráfico simple de barras o líneas, 800×450, con título, unidad y fuente."""
    tipo = spec.get("tipo", "barras")
    dec = int(spec.get("decimales", 1))
    etiquetas = [str(e) for e in spec["etiquetas"]]
    valores = [float(v) for v in spec["valores"]]
    titulo = escape(spec.get("titulo", ""))
    fuente = escape(spec.get("fuente", ""))
    unidad = escape(spec.get("unidad", ""))
    W, H = 800, 450
    x0, x1, y0, y1 = 60, W - 30, 120, H - 80  # área del gráfico
    lo = min(0.0, min(valores)) if tipo == "barras" else min(valores)
    hi = max(0.0, max(valores)) if tipo == "barras" else max(valores)
    if hi == lo:
        hi, lo = hi + 1, lo - 1
    if tipo == "lineas":
        margen = (hi - lo) * 0.12
        hi, lo = hi + margen, lo - margen

    def Y(v: float) -> float:
        return y1 - (y1 - y0) * (v - lo) / (hi - lo)

    n = len(valores)
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{titulo}">',
        f'<rect width="{W}" height="{H}" fill="{PAPEL}"/>',
        f'<text x="{x0 - 40}" y="40" font-family="Newsreader, Georgia, serif" font-size="34" font-weight="600" fill="{TINTA}">{titulo}</text>',
        f'<text x="{x0 - 40}" y="80" font-family="Public Sans, Helvetica, sans-serif" font-size="22" fill="{GRIS}">{unidad}</text>',
    ]
    # líneas guía: mínimo, cero (si aplica) y máximo
    guias = sorted({lo, hi} | ({0.0} if lo < 0 < hi or tipo == "barras" else set()))
    for g in guias:
        partes.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" stroke="{NIEBLA}" stroke-width="{2 if g == 0 else 1}"/>')
    paso = (x1 - x0) / n
    if tipo == "barras":
        ancho = paso * 0.62
        for i, v in enumerate(valores):
            cx = x0 + paso * (i + 0.5)
            ytop, ybase = Y(max(v, 0)), Y(min(v, 0))
            color = BAJA if v < 0 else (COBRE if i == n - 1 else CARDENILLO)
            partes.append(f'<rect x="{cx - ancho / 2:.1f}" y="{ytop:.1f}" width="{ancho:.1f}" height="{max(ybase - ytop, 1):.1f}" fill="{color}"/>')
            alto = ybase - ytop
            if v >= 0:
                ty, color_t = ytop - 10, TINTA
            elif alto > 44:  # dentro de la barra, cerca de su extremo
                ty, color_t = ybase - 14, PAPEL
            else:
                ty, color_t = ybase + 26, TINTA
            partes.append(f'<text x="{cx:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="Public Sans, Helvetica, sans-serif" font-size="24" font-weight="700" fill="{color_t}">{_num(v, dec)}</text>')
    else:
        pts = []
        for i, v in enumerate(valores):
            cx = x0 + paso * (i + 0.5)
            pts.append(f"{cx:.1f},{Y(v):.1f}")
        partes.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CARDENILLO}" stroke-width="3" stroke-linejoin="round"/>')
        lx, ly = pts[-1].split(",")
        partes.append(f'<circle cx="{lx}" cy="{ly}" r="6" fill="{COBRE}"/>')
        partes.append(f'<text x="{float(lx) - 10:.1f}" y="{float(ly) - 14:.1f}" text-anchor="end" font-family="Public Sans, Helvetica, sans-serif" font-size="24" font-weight="700" fill="{TINTA}">{_num(valores[-1], dec)}</text>')
        partes.append(f'<text x="{x0 + paso * 0.5:.1f}" y="{Y(valores[0]) - 14:.1f}" font-family="Public Sans, Helvetica, sans-serif" font-size="22" fill="{GRIS}">{_num(valores[0], dec)}</text>')
    salto = max(1, n // 8)
    for i, e in enumerate(etiquetas):
        if i % salto == 0 or i == n - 1:
            cx = x0 + paso * (i + 0.5)
            partes.append(f'<text x="{cx:.1f}" y="{y1 + 40}" text-anchor="middle" font-family="Public Sans, Helvetica, sans-serif" font-size="22" fill="{TINTA}">{escape(e)}</text>')
    partes.append(f'<text x="{x0 - 40}" y="{H - 10}" font-family="Public Sans, Helvetica, sans-serif" font-size="17" fill="{GRIS}">Fuente: {fuente}</text>')
    partes.append("</svg>")
    return "\n".join(partes)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print("Uso: python -m gaceta.graficos spec.json salida.svg", file=sys.stderr)
        return 2
    spec = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    out = Path(argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(grafico(spec), encoding="utf-8")
    print(f"Gráfico escrito en {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
