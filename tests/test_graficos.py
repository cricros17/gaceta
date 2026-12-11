import json
import subprocess
import sys
import xml.etree.ElementTree as ET

from gaceta.graficos import grafico, minigrafico


def test_minigrafico_genera_svg_valido():
    svg = str(minigrafico([1, 3, 2, 5], "sube"))
    assert svg.startswith("<svg")
    ET.fromstring(svg)  # XML bien formado
    assert "polyline" in svg


def test_minigrafico_sin_serie_o_con_un_punto_no_dibuja():
    assert str(minigrafico([], "plana")) == ""
    assert str(minigrafico([4], "plana")) == ""


def test_minigrafico_serie_constante_no_divide_por_cero():
    ET.fromstring(str(minigrafico([2, 2, 2], "plana")))


def test_grafico_de_barras_es_svg_con_titulo_y_fuente():
    svg = grafico({"tipo": "barras", "titulo": "Exportaciones <cobre> & más",
                   "fuente": "Banco Central, 10 dic 2026", "unidad": "US$ mm",
                   "etiquetas": ["sep", "oct", "nov"], "valores": [4100, 4350.5, -200]})
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert "Exportaciones &lt;cobre&gt; &amp; más" in svg
    assert "Banco Central, 10 dic 2026" in svg
    assert svg.count("<rect") >= 3


def test_grafico_de_lineas_es_svg():
    svg = grafico({"tipo": "lineas", "titulo": "Dólar", "fuente": "BCCh", "unidad": "$",
                   "etiquetas": ["1", "2", "3", "4"], "valores": [950, 948.2, 955, 951]})
    ET.fromstring(svg)
    assert "polyline" in svg


def test_cli_escribe_el_archivo(tmp_path):
    spec = tmp_path / "g.json"
    spec.write_text(json.dumps({"tipo": "barras", "titulo": "T", "fuente": "F", "unidad": "%",
                                "etiquetas": ["a", "b"], "valores": [1, 2]}), encoding="utf-8")
    out = tmp_path / "g.svg"
    r = subprocess.run([sys.executable, "-m", "gaceta.graficos", str(spec), str(out)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    ET.fromstring(out.read_text(encoding="utf-8"))


def test_grafico_respeta_decimales_y_no_monta_etiquetas_negativas():
    svg = grafico({"tipo": "barras", "titulo": "T", "fuente": "F", "unidad": "%", "decimales": 2,
                   "etiquetas": ["Dow Jones", "IPSA"], "valores": [-3.13, -1.38]})
    assert "-3,13" in svg and "-1,38" in svg
    root = ET.fromstring(svg)
    ns = "{http://www.w3.org/2000/svg}"
    ys_valores = [float(t.get("y")) for t in root.iter(ns + "text") if t.text in ("-3,13", "-1,38")]
    ys_categorias = [float(t.get("y")) for t in root.iter(ns + "text") if t.text in ("Dow Jones", "IPSA")]
    assert max(ys_valores) < min(ys_categorias) - 20
