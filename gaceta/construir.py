"""Generador del sitio estático de La Gaceta.

Uso: python -m gaceta.construir [dir_ediciones] [dir_salida]
     (por defecto: ediciones/ → public/)

Valida cada edición; las inválidas se saltan y se reportan por stderr sin
romper el build. La portada (index.html) es la edición válida más reciente.
"""
from __future__ import annotations

import json
import shutil
import sys
from datetime import date
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from gaceta.graficos import minigrafico
from gaceta.validar import SECCIONES, validar_edicion

RAIZ_REPO = Path(__file__).resolve().parent.parent
PLANTILLAS = RAIZ_REPO / "site" / "plantillas"
ESTATICO = RAIZ_REPO / "site" / "estatico"

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
DIAS_CORTOS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]

NOMBRES_SECCION = {
    "economia": "Economía",
    "organizacion": "Administración y organización",
    "emprendimiento": "Emprendimiento",
    "startups": "Startups",
}
NOMBRES_CORTOS_SECCION = {"economia": "Economía", "organizacion": "Adm. y Org.", "emprendimiento": "Emprendimiento", "startups": "Startups"}
NOMBRES_TIPO = {"noticia": "Noticia", "caso": "El caso", "historia": "La historia", "breve": "Breve"}

# Cómo se presenta cada indicador: prefijo, sufijo, decimales y etiqueta corta.
FORMATO_DATOS = {
    "Dólar observado": {"prefijo": "$", "sufijo": "", "dec": 2, "corto": "Dólar"},
    "UF": {"prefijo": "$", "sufijo": "", "dec": 2, "corto": "UF"},
    "IPSA": {"prefijo": "", "sufijo": "", "dec": 2, "corto": "IPSA"},
    "Cobre": {"prefijo": "US$", "sufijo": "/lb", "dec": 2, "corto": "Cobre"},
    "IPC": {"prefijo": "", "sufijo": "%", "dec": 1, "corto": "IPC"},
    "TPM": {"prefijo": "", "sufijo": "%", "dec": 2, "corto": "TPM"},
    "S&P 500": {"prefijo": "", "sufijo": "", "dec": 2, "corto": "S&P 500"},
    "Brent": {"prefijo": "US$", "sufijo": "", "dec": 2, "corto": "Brent"},
}


# ---------- formatos en español (sin depender del locale) ----------

def fecha_larga(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{DIAS[d.weekday()]} {d.day} de {MESES[d.month - 1]} de {d.year}"


def fecha_corta(iso: str) -> str:
    """'2026-12-11' → '11 dic'; '2026-11' → 'nov 2026'."""
    if not iso:
        return ""
    if len(iso) == 7:
        return f"{MESES_CORTOS[int(iso[5:7]) - 1]} {iso[:4]}"
    d = date.fromisoformat(iso)
    return f"{d.day} {MESES_CORTOS[d.month - 1]}"


def fecha_cabecera(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{DIAS_CORTOS[d.weekday()]} {d.day} {MESES_CORTOS[d.month - 1]} {d.year}"


def formato_numero(valor: float, dec: int = 2) -> str:
    s = f"{abs(valor):,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-" if valor < 0 else "") + s


def minutos_lectura(m: float) -> str:
    """Minutos de lectura como entero, mínimo 1: 0.5 → '1 min'."""
    return f"{max(1, round(m))} min"


def presentar_dato(d: dict) -> dict:
    fmt = FORMATO_DATOS.get(d.get("nombre"), {"prefijo": "", "sufijo": "", "dec": 2, "corto": d.get("nombre")})
    valor = d.get("valor")
    var = d.get("variacion")
    out = {
        "nombre": d.get("nombre"),
        "corto": fmt["corto"],
        "sin_dato": valor is None,
        "valor": None,
        "variacion": None,
        "tendencia": "plana",
        "fecha": "",
        "periodo": d.get("periodo") or "",
        "fuente": d.get("fuente") or "",
        "serie": d.get("serie") or [],
    }
    if valor is None:
        return out
    out["valor"] = f"{fmt['prefijo']}{formato_numero(valor, fmt['dec'])}{fmt['sufijo']}"
    if var is not None:
        unidad = d.get("variacion_unidad", "%")
        signo = "+" if var > 0 else ""
        dec = 0 if unidad == "pb" else 2
        sep = " " if unidad != "%" else ""
        out["variacion"] = f"{signo}{formato_numero(var, dec)}{sep}{unidad}"
        out["tendencia"] = "sube" if var > 0 else "baja" if var < 0 else "plana"
    out["fecha"] = fecha_corta(d.get("fecha_dato", ""))
    return out


def parrafos(cuerpo: str) -> list[dict]:
    """Divide el cuerpo en párrafos (línea en blanco). '## ' marca un intertítulo."""
    bloques = []
    for b in cuerpo.replace("\r\n", "\n").split("\n\n"):
        b = b.strip()
        if not b:
            continue
        if b.startswith("## "):
            bloques.append({"tipo": "intertitulo", "texto": b[3:].strip()})
        else:
            bloques.append({"tipo": "parrafo", "texto": " ".join(b.split("\n"))})
    return bloques


# ---------- carga ----------

def cargar_ediciones(dir_ediciones: Path) -> list[dict]:
    """Carga y valida todas las ediciones. Devuelve las válidas, de la más nueva a la más vieja."""
    validas = []
    for f in sorted(dir_ediciones.glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"[gaceta] {f.name}: JSON ilegible, se salta ({e})", file=sys.stderr)
            continue
        errs = validar_edicion(data, dir_ediciones)
        if isinstance(data, dict) and data.get("fecha") != f.stem:
            errs.append(f"el nombre del archivo no coincide con la fecha ({data.get('fecha')})")
        if errs:
            print(f"[gaceta] {f.name}: edición inválida, se salta:", file=sys.stderr)
            for e in errs:
                print(f"    - {e}", file=sys.stderr)
            continue
        validas.append(data)
    validas.sort(key=lambda d: d["fecha"], reverse=True)
    return validas


def preparar(ed: dict, dir_ediciones: Path) -> dict:
    """Agrega a la edición lo que las plantillas necesitan (formatos, orden, imágenes)."""

    def imagen(img):
        if not img:
            return None
        existe = (dir_ediciones / img["archivo"]).is_file()
        return {**img, "existe": existe}

    piezas = []
    secciones = []
    for s in SECCIONES:
        lista = []
        for p in ed["secciones"][s]:
            pp = {**p, "seccion": s, "nombre_seccion": NOMBRES_SECCION[s],
                  "nombre_tipo": NOMBRES_TIPO[p["tipo"]], "imagen": imagen(p.get("imagen")),
                  "bloques": parrafos(p["cuerpo"]),
                  "fuentes": [{**f, "fecha_corta": fecha_corta(f["fecha"])} for f in p["fuentes"]]}
            lista.append(pp)
            piezas.append(pp)
        secciones.append({"clave": s, "nombre": NOMBRES_SECCION[s], "corto": NOMBRES_CORTOS_SECCION[s],
                          "piezas": lista, "minutos": sum(p["minutos"] for p in lista)})
    for i, p in enumerate(piezas):
        p["anterior"] = piezas[i - 1] if i > 0 else None
        p["siguiente"] = piezas[i + 1] if i + 1 < len(piezas) else None
        p["n"], p["total"] = i + 1, len(piezas)
    por_id = {p["id"]: p for p in piezas}
    titular = {**ed["titular"], "imagen": imagen(ed["titular"].get("imagen")),
               "pieza": por_id[ed["titular"]["pieza_id"]]}
    minutos = sum(p["minutos"] for p in piezas)
    return {
        "fecha": ed["fecha"],
        "fecha_larga": fecha_larga(ed["fecha"]),
        "fecha_cabecera": fecha_cabecera(ed["fecha"]),
        "datos": [presentar_dato(d) for d in ed["datos"]],
        "titular": titular,
        "secciones": secciones,
        "piezas": piezas,
        "para_pensar": ed["para_pensar"],
        "fe_de_erratas": ed["fe_de_erratas"],
        "verificacion": ed["verificacion"],
        "minutos": round(minutos),
    }


# ---------- render ----------

def _entorno() -> Environment:
    env = Environment(loader=FileSystemLoader(PLANTILLAS), autoescape=select_autoescape(default=True),
                      trim_blocks=True, lstrip_blocks=True)
    env.globals["minigrafico"] = minigrafico
    env.filters["min"] = minutos_lectura
    return env


def construir_sitio(dir_ediciones: Path, dir_salida: Path) -> None:
    dir_ediciones, dir_salida = Path(dir_ediciones), Path(dir_salida)
    env = _entorno()
    ediciones = [preparar(e, dir_ediciones) for e in cargar_ediciones(dir_ediciones)]

    if dir_salida.exists():
        shutil.rmtree(dir_salida)
    dir_salida.mkdir(parents=True)

    portada = env.get_template("portada.html")
    pieza_t = env.get_template("pieza.html")
    archivo_t = env.get_template("archivo.html")

    def escribir(ruta: Path, html: str) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(html, encoding="utf-8")

    for i, ed in enumerate(ediciones):
        carpeta = dir_salida / ed["fecha"]
        escribir(carpeta / "index.html", portada.render(ed=ed, raiz="../", base_ed="", es_inicio=False))
        for p in ed["piezas"]:
            escribir(carpeta / f"{p['id']}.html", pieza_t.render(ed=ed, p=p, raiz="../"))

    ultima = ediciones[0] if ediciones else None
    escribir(dir_salida / "index.html",
             portada.render(ed=ultima, raiz="", base_ed=f"{ultima['fecha']}/" if ultima else "", es_inicio=True))
    escribir(dir_salida / "archivo.html", archivo_t.render(ediciones=ediciones, raiz=""))

    if ESTATICO.is_dir():
        shutil.copytree(ESTATICO, dir_salida / "estatico")
    img = dir_ediciones / "img"
    if img.is_dir():
        shutil.copytree(img, dir_salida / "img")
    (dir_salida / ".nojekyll").write_text("", encoding="utf-8")
    print(f"[gaceta] {len(ediciones)} edición(es) publicadas en {dir_salida}", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dir_ed = Path(argv[0]) if argv else RAIZ_REPO / "ediciones"
    dir_out = Path(argv[1]) if len(argv) > 1 else RAIZ_REPO / "public"
    construir_sitio(dir_ed, dir_out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
