"""Validador de ediciones de La Gaceta.

Uso: python -m gaceta.validar ediciones/AAAA-MM-DD.json

Devuelve los errores en español. Una lista vacía significa que la edición
se puede publicar. La validación es a mano (dicts), sin librería de schemas.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path, PurePosixPath

SECCIONES = ("economia", "organizacion", "emprendimiento", "startups")
TIPOS_PIEZA = {"noticia", "caso", "historia", "breve"}
TIPOS_IMAGEN = {"grafico", "ilustracion", "foto_libre"}
INDICADORES = ("Dólar observado", "UF", "IPSA", "Cobre", "IPC", "TPM", "S&P 500", "Brent")
MINUTOS_MIN, MINUTOS_MAX = 10, 15
PIEZAS_MIN, PIEZAS_MAX = 1, 4
MAX_PALABRAS_CITA = 14  # "menos de 15 palabras"

RE_FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_MES = re.compile(r"^\d{4}-\d{2}$")
RE_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
RE_CITAS = [re.compile(p, re.S) for p in (r"«(.*?)»", r"“(.*?)”", r'"(.*?)"')]


def _texto(v) -> bool:
    return isinstance(v, str) and v.strip() != ""


def _numero(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _fecha_valida(s) -> date | None:
    if not isinstance(s, str) or not RE_FECHA.match(s):
        return None
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def _mes_valido(s) -> bool:
    if not isinstance(s, str) or not RE_MES.match(s):
        return False
    return 1 <= int(s[5:7]) <= 12


def _validar_imagen(img, donde: str, errs: list[str]) -> None:
    if img is None or img == {}:
        return
    if not isinstance(img, dict):
        errs.append(f"{donde}: 'imagen' debe ser un objeto o null")
        return
    tipo = img.get("tipo")
    if tipo not in TIPOS_IMAGEN:
        errs.append(f"{donde}: tipo de imagen '{tipo}' no permitido (solo grafico, ilustracion o foto_libre)")
    archivo = img.get("archivo")
    if not _texto(archivo):
        errs.append(f"{donde}: la imagen no tiene 'archivo'")
    else:
        p = PurePosixPath(archivo)
        if p.is_absolute() or ".." in p.parts or "\\" in archivo or ":" in archivo:
            errs.append(f"{donde}: el 'archivo' de la imagen debe ser una ruta relativa dentro de ediciones/ ('{archivo}')")
    if not _texto(img.get("alt")):
        errs.append(f"{donde}: la imagen no tiene texto 'alt'")
    if tipo == "foto_libre":
        for campo in ("credito", "licencia"):
            if not _texto(img.get(campo)):
                errs.append(f"{donde}: foto_libre sin '{campo}' (obligatorio para fotos de bancos libres)")


def _validar_citas(texto: str, donde: str, errs: list[str]) -> None:
    for patron in RE_CITAS:
        for m in patron.finditer(texto):
            palabras = len(m.group(1).split())
            if palabras > MAX_PALABRAS_CITA:
                errs.append(f"{donde}: cita textual de {palabras} palabras (máximo {MAX_PALABRAS_CITA})")


def _validar_datos(datos, fecha_ed: date | None, errs: list[str]) -> None:
    if not isinstance(datos, list):
        errs.append("'datos' debe ser una lista")
        return
    nombres = []
    for i, d in enumerate(datos):
        if not isinstance(d, dict):
            errs.append(f"datos[{i}]: debe ser un objeto")
            continue
        nombre = d.get("nombre") if _texto(d.get("nombre")) else f"datos[{i}]"
        nombres.append(nombre)
        donde = f"dato '{nombre}'"
        if "valor" not in d:
            errs.append(f"{donde}: falta 'valor' (usa null si no hay dato)")
            continue
        valor = d["valor"]
        if valor is None:
            continue  # "sin dato": no se exige fecha ni fuente
        if not _numero(valor):
            errs.append(f"{donde}: 'valor' debe ser un número o null")
        var = d.get("variacion")
        if var is not None and not _numero(var):
            errs.append(f"{donde}: 'variacion' debe ser un número o null")
        if not _texto(d.get("fuente")):
            errs.append(f"{donde}: falta 'fuente'")
        fd = d.get("fecha_dato")
        f = _fecha_valida(fd)
        if f is None and not _mes_valido(fd):
            errs.append(f"{donde}: falta 'fecha_dato' válida (AAAA-MM-DD, o AAAA-MM para datos mensuales)")
        elif f is not None and fecha_ed is not None and f > fecha_ed:
            errs.append(f"{donde}: 'fecha_dato' {fd} es posterior a la edición")
        serie = d.get("serie")
        if serie is not None and (not isinstance(serie, list) or not all(_numero(x) for x in serie)):
            errs.append(f"{donde}: 'serie' debe ser una lista de números")
    for ind in INDICADORES:
        if ind not in nombres:
            errs.append(f"falta el indicador obligatorio '{ind}' en 'datos' (si no hay dato, usa valor null)")


def _validar_pieza(p, seccion: str, i: int, errs: list[str]) -> str | None:
    if not isinstance(p, dict):
        errs.append(f"{seccion}[{i}]: la pieza debe ser un objeto")
        return None
    pid = p.get("id")
    if not _texto(pid) or not RE_ID.match(pid):
        errs.append(f"{seccion}[{i}]: 'id' inválido ('{pid}'); usa minúsculas, números y guiones")
        pid = None
    donde = f"pieza '{pid or f'{seccion}[{i}]'}'"
    if p.get("tipo") not in TIPOS_PIEZA:
        errs.append(f"{donde}: 'tipo' debe ser noticia, caso, historia o breve")
    for campo in ("titulo", "entrada", "cuerpo"):
        if not _texto(p.get(campo)):
            errs.append(f"{donde}: falta '{campo}'")
        else:
            _validar_citas(p[campo], donde, errs)
    m = p.get("minutos")
    if not _numero(m) or m <= 0:
        errs.append(f"{donde}: 'minutos' debe ser un número mayor que 0")
    _validar_imagen(p.get("imagen"), donde, errs)
    fuentes = p.get("fuentes")
    if not isinstance(fuentes, list) or not fuentes:
        errs.append(f"{donde}: no tiene fuentes (cada pieza necesita al menos una, con link y fecha)")
    else:
        for j, f in enumerate(fuentes):
            dj = f"{donde}, fuente {j + 1}"
            if not isinstance(f, dict):
                errs.append(f"{dj}: debe ser un objeto")
                continue
            if not _texto(f.get("medio")):
                errs.append(f"{dj}: falta 'medio'")
            url = f.get("url")
            if not _texto(url) or not re.match(r"^https?://", url):
                errs.append(f"{dj}: 'url' debe empezar con http:// o https://")
            if _fecha_valida(f.get("fecha")) is None:
                errs.append(f"{dj}: falta 'fecha' válida (AAAA-MM-DD)")
    return pid


def validar_edicion(data: dict, raiz_img: Path | None = None) -> list[str]:
    """Valida una edición. Devuelve la lista de errores (vacía = válida).

    `raiz_img` es el directorio contra el que se resuelven las rutas de imagen
    (normalmente `ediciones/`). Una imagen inexistente NO es un error: el sitio
    la muestra sin imagen y con su texto alternativo.
    """
    errs: list[str] = []
    if not isinstance(data, dict):
        return ["la edición debe ser un objeto JSON"]

    fecha_ed = _fecha_valida(data.get("fecha"))
    if fecha_ed is None:
        errs.append("falta 'fecha' válida de la edición (AAAA-MM-DD)")

    _validar_datos(data.get("datos"), fecha_ed, errs)

    ids: list[str] = []
    total_min = 0.0
    secciones = data.get("secciones")
    if not isinstance(secciones, dict):
        errs.append("falta 'secciones'")
        secciones = {}
    for s in SECCIONES:
        piezas = secciones.get(s)
        if not isinstance(piezas, list):
            errs.append(f"falta la sección '{s}'")
            continue
        if not PIEZAS_MIN <= len(piezas) <= PIEZAS_MAX:
            errs.append(f"la sección '{s}' tiene {len(piezas)} piezas (debe tener entre {PIEZAS_MIN} y {PIEZAS_MAX})")
        for i, p in enumerate(piezas):
            pid = _validar_pieza(p, s, i, errs)
            if pid:
                if pid in ids:
                    errs.append(f"id '{pid}' repetido")
                ids.append(pid)
            if isinstance(p, dict) and _numero(p.get("minutos")):
                total_min += p["minutos"]
    for extra in set(secciones) - set(SECCIONES):
        errs.append(f"sección desconocida '{extra}'")

    if secciones and not MINUTOS_MIN <= total_min <= MINUTOS_MAX:
        errs.append(f"la edición suma {total_min:g} minutos de lectura (debe estar entre {MINUTOS_MIN} y {MINUTOS_MAX})")

    titular = data.get("titular")
    if not isinstance(titular, dict):
        errs.append("falta 'titular'")
    else:
        for campo in ("titulo", "bajada"):
            if not _texto(titular.get(campo)):
                errs.append(f"titular: falta '{campo}'")
        pid = titular.get("pieza_id")
        if pid not in ids:
            errs.append(f"titular: 'pieza_id' '{pid}' no corresponde a ninguna pieza")
        _validar_imagen(titular.get("imagen"), "titular", errs)

    if not _texto(data.get("para_pensar")):
        errs.append("falta 'para_pensar'")

    fe = data.get("fe_de_erratas")
    if not isinstance(fe, list) or not all(_texto(x) for x in fe):
        errs.append("'fe_de_erratas' debe ser una lista de textos (vacía si no hay)")

    ver = data.get("verificacion")
    if not isinstance(ver, dict):
        errs.append("falta 'verificacion'")
    else:
        pd = ver.get("piezas_descartadas")
        if not isinstance(pd, int) or isinstance(pd, bool) or pd < 0:
            errs.append("verificacion: 'piezas_descartadas' debe ser un entero >= 0")
        if not isinstance(ver.get("notas"), str):
            errs.append("verificacion: 'notas' debe ser texto")

    return errs


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print("Uso: python -m gaceta.validar ediciones/AAAA-MM-DD.json [...]")
        return 2
    hay_errores = False
    for ruta in argv:
        archivo = Path(ruta)
        try:
            data = json.loads(archivo.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"{ruta}: no se pudo leer el JSON: {e}")
            hay_errores = True
            continue
        errs = validar_edicion(data, archivo.parent)
        if data.get("fecha") and archivo.stem != data.get("fecha"):
            errs.append(f"el nombre del archivo ({archivo.name}) no coincide con 'fecha' ({data.get('fecha')})")
        if errs:
            hay_errores = True
            print(f"{ruta}: {len(errs)} error(es)")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"{ruta}: OK")
    return 1 if hay_errores else 0


if __name__ == "__main__":
    sys.exit(main())
