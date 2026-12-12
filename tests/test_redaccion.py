import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
REDACCION = RAIZ / "redaccion"
ROLES = ["director", "mesa-datos", "redactor-economia", "redactor-organizacion",
         "redactor-emprendimiento", "redactor-startups", "verificador", "editor-portada"]
ENCABEZADOS = ["## Quién eres", "## Qué recibes", "## Qué entregas", "## Reglas", "## Checklist antes de entregar"]


@pytest.mark.parametrize("rol", ROLES)
def test_cada_rol_tiene_los_cinco_encabezados(rol):
    texto = (REDACCION / "roles" / f"{rol}.md").read_text(encoding="utf-8")
    sin_codigo = re.sub(r"^```.*?^```", "", texto, flags=re.M | re.S)
    h2 = [l.strip() for l in sin_codigo.splitlines() if l.startswith("## ")]
    assert h2 == ENCABEZADOS


def test_manual_estilo_tiene_ejemplos_buenos_y_malos():
    texto = (REDACCION / "manual-estilo.md").read_text(encoding="utf-8")
    assert len(re.findall(r"^### Entrada buena", texto, re.M)) >= 2
    assert len(re.findall(r"^### Entrada mala", texto, re.M)) >= 2


@pytest.mark.parametrize("archivo", ["linea-editorial.md", "manual-estilo.md", "fuentes.md"])
def test_documentos_base_existen(archivo):
    assert len((REDACCION / archivo).read_text(encoding="utf-8")) > 500


def test_flujo_semanal_insumos_y_pauta():
    insumos = (RAIZ / "RUN-INSUMOS.md").read_text(encoding="utf-8")
    pauta = (RAIZ / "RUN-PAUTA.md").read_text(encoding="utf-8")
    assert "pauta/insumos/" in insumos      # Antigravity entrega los insumos
    assert "pauta/insumos/" in pauta        # el director (Claude) los lee
    assert "Claude" in pauta and "director" in pauta.lower()
