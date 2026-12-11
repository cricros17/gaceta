import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

from gaceta.validar import validar_edicion

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def edicion():
    return json.loads((FIXTURES / "edicion_valida.json").read_text(encoding="utf-8"))


def errores(data):
    return validar_edicion(data, FIXTURES)


def pieza(data, seccion, i=0):
    return data["secciones"][seccion][i]


def test_fixture_valida_no_tiene_errores(edicion):
    assert errores(edicion) == []


def test_pieza_sin_fuentes_es_error(edicion):
    pieza(edicion, "organizacion")["fuentes"] = []
    errs = errores(edicion)
    assert errs
    assert any("org-1" in e for e in errs)


def test_fuente_sin_fecha_es_error(edicion):
    del pieza(edicion, "economia")["fuentes"][0]["fecha"]
    assert any("eco-1" in e and "fecha" in e for e in errores(edicion))


def test_dato_sin_fecha_dato_es_error(edicion):
    edicion["datos"][0]["fecha_dato"] = ""
    assert any("Dólar observado" in e for e in errores(edicion))


def test_dato_valor_null_es_valido(edicion):
    for d in edicion["datos"]:
        if d["nombre"] == "UF":
            d["valor"] = None
            d["variacion"] = None
            d["fecha_dato"] = ""
            d["fuente"] = ""
    assert errores(edicion) == []


def test_minutos_total_mayor_a_15_es_error(edicion):
    pieza(edicion, "organizacion")["minutos"] = 9
    assert any("minutos" in e for e in errores(edicion))


def test_minutos_total_menor_a_10_es_error(edicion):
    pieza(edicion, "organizacion")["minutos"] = 1
    assert any("minutos" in e for e in errores(edicion))


@pytest.mark.parametrize("campo", ["credito", "licencia"])
def test_foto_libre_sin_credito_o_licencia_es_error(edicion, campo):
    img = {"tipo": "foto_libre", "archivo": "img/2026-12-14/puerto.jpg",
           "credito": "Ana Pérez / Unsplash", "licencia": "Unsplash License", "alt": "Un puerto"}
    img[campo] = ""
    pieza(edicion, "emprendimiento")["imagen"] = img
    assert any("emp-1" in e and campo in e for e in errores(edicion))


def test_tipo_imagen_desconocido_es_error(edicion):
    pieza(edicion, "economia")["imagen"]["tipo"] = "foto_prensa"
    assert any("foto_prensa" in e for e in errores(edicion))


def test_seccion_faltante_es_error(edicion):
    del edicion["secciones"]["emprendimiento"]
    assert any("emprendimiento" in e for e in errores(edicion))


def test_titular_apunta_a_pieza_inexistente_es_error(edicion):
    edicion["titular"]["pieza_id"] = "no-existe"
    assert any("no-existe" in e for e in errores(edicion))


# --- Reglas extra derivadas de la spec ---

def test_indicador_obligatorio_faltante_es_error(edicion):
    edicion["datos"] = [d for d in edicion["datos"] if d["nombre"] != "Cobre"]
    assert any("Cobre" in e for e in errores(edicion))


def test_cita_de_15_palabras_o_mas_es_error(edicion):
    larga = "«" + " ".join(["palabra"] * 15) + "»"
    pieza(edicion, "economia")["cuerpo"] += "\n\nDijo: " + larga
    assert any("cita" in e for e in errores(edicion))


def test_cita_corta_es_valida(edicion):
    pieza(edicion, "economia")["cuerpo"] += "\n\nDijo: «esto es una cita corta y permitida»."
    assert errores(edicion) == []


def test_ids_duplicados_es_error(edicion):
    pieza(edicion, "economia", 1)["id"] = "eco-1"
    assert any("eco-1" in e and "repetido" in e for e in errores(edicion))


def test_fecha_dato_posterior_a_la_edicion_es_error(edicion):
    edicion["datos"][0]["fecha_dato"] = "2026-12-20"
    assert any("Dólar observado" in e for e in errores(edicion))


def test_url_no_http_es_error(edicion):
    pieza(edicion, "economia")["fuentes"][0]["url"] = "javascript:alert(1)"
    assert any("url" in e for e in errores(edicion))


def test_ruta_de_imagen_que_sale_del_directorio_es_error(edicion):
    pieza(edicion, "economia")["imagen"]["archivo"] = "../../etc/passwd"
    assert any("archivo" in e for e in errores(edicion))


def test_cli_sale_con_1_si_hay_errores(tmp_path, edicion):
    del edicion["secciones"]["economia"]
    f = tmp_path / "2026-12-14.json"
    f.write_text(json.dumps(edicion), encoding="utf-8")
    r = subprocess.run([sys.executable, "-m", "gaceta.validar", str(f)], capture_output=True, text=True)
    assert r.returncode == 1
    assert "economia" in r.stdout


def test_cli_sale_con_0_si_es_valida(tmp_path, edicion):
    f = tmp_path / "2026-12-14.json"
    f.write_text(json.dumps(edicion), encoding="utf-8")
    r = subprocess.run([sys.executable, "-m", "gaceta.validar", str(f)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_seccion_startups_es_obligatoria(edicion):
    del edicion["secciones"]["startups"]
    assert any("startups" in e for e in errores(edicion))
