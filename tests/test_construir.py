import json
import re
import shutil
from pathlib import Path

import pytest

from gaceta.construir import construir_sitio, fecha_larga, formato_numero

FIXTURES = Path(__file__).parent / "fixtures" / "ediciones"


@pytest.fixture
def ediciones(tmp_path):
    d = tmp_path / "ediciones"
    shutil.copytree(FIXTURES, d)
    return d


@pytest.fixture
def salida(tmp_path):
    return tmp_path / "public"


def leer(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def editar(ediciones: Path, fecha: str, fn) -> None:
    f = ediciones / f"{fecha}.json"
    data = json.loads(leer(f))
    fn(data)
    f.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def test_index_usa_la_edicion_mas_reciente(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    assert "lunes 14 de diciembre de 2026" in html
    assert "Titular del lunes 14" in html
    assert "Titular del viernes 11" not in html


def test_archivo_lista_todas_las_ediciones_validas(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "archivo.html")
    assert "2026-12-14/" in html and "2026-12-11/" in html
    assert "Titular del lunes 14" in html and "Titular del viernes 11" in html


def test_edicion_invalida_no_rompe_el_build(ediciones, salida, capsys):
    editar(ediciones, "2026-12-14", lambda d: d["secciones"].pop("economia"))
    construir_sitio(ediciones, salida)
    assert "2026-12-14" in capsys.readouterr().err
    assert not (salida / "2026-12-14").exists()
    assert (salida / "2026-12-11" / "index.html").exists()
    # la portada cae a la última edición válida
    assert "Titular del viernes 11" in leer(salida / "index.html")


def test_json_corrupto_no_rompe_el_build(ediciones, salida):
    (ediciones / "2026-12-15.json").write_text("{esto no es json", encoding="utf-8")
    construir_sitio(ediciones, salida)
    assert "Titular del lunes 14" in leer(salida / "index.html")


def test_dato_null_se_muestra_como_sin_dato(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    franja = html[html.index('class="datos"'):]
    franja = franja[:franja.index("</section>")]
    bloque = franja[franja.index("S&amp;P 500"):]
    bloque = bloque[:bloque.index("</li>")]
    assert "sin dato" in bloque
    assert "None" not in bloque
    assert not re.search(r">\s*0\s*<", bloque)


def test_contenido_se_escapa(ediciones, salida):
    def malo(d):
        d["secciones"]["economia"][0]["titulo"] = "Ñandú & <script>alert('x')</script> \"comillas\""
    editar(ediciones, "2026-12-14", malo)
    construir_sitio(ediciones, salida)
    pieza = leer(salida / "2026-12-14" / "eco-1.html")
    assert "<script>alert" not in pieza
    assert "&lt;script&gt;" in pieza
    assert "Ñandú &amp;" in pieza


def test_imagen_inexistente_muestra_alt_sin_romper(ediciones, salida):
    construir_sitio(ediciones, salida)
    pieza = leer(salida / "2026-12-14" / "org-1.html")  # ilustración que no existe
    assert "Ilustración de prueba" in pieza
    assert "ilustracion.svg" not in pieza
    existente = leer(salida / "2026-12-14" / "eco-1.html")  # gráfico que sí existe
    assert 'src="../img/2026-12-14/grafico.svg"' in existente
    assert (salida / "img" / "2026-12-14" / "grafico.svg").exists()


def test_fuentes_aparecen_con_link_al_final_de_cada_pieza(ediciones, salida):
    construir_sitio(ediciones, salida)
    for pid in ("eco-1", "eco-2", "org-1", "org-2", "emp-1", "emp-2"):
        html = leer(salida / "2026-12-14" / f"{pid}.html")
        assert 'href="https://www.bcentral.cl/"' in html
        cuerpo = html.index("Segundo párrafo de prueba")
        assert html.index('class="fuentes"') > cuerpo


def test_fecha_de_la_edicion_visible_en_portada(ediciones, salida):
    # Review Focus 1: día sin edición nueva → la portada muestra la última, con su fecha visible
    (ediciones / "2026-12-14.json").unlink()
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    assert "viernes 11 de diciembre de 2026" in html
    assert "Titular del viernes 11" in html


def test_sin_ediciones_validas_genera_portada_de_aviso(tmp_path):
    vacio = tmp_path / "vacio"
    vacio.mkdir()
    construir_sitio(vacio, tmp_path / "public")
    assert "Aún no hay ediciones" in leer(tmp_path / "public" / "index.html")


def test_ipc_muestra_su_mes_y_no_hoy(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    assert "noviembre 2026" in html


def test_formatos_en_espanol():
    assert fecha_larga("2026-12-14") == "lunes 14 de diciembre de 2026"
    assert fecha_larga("2026-12-11") == "viernes 11 de diciembre de 2026"
    assert formato_numero(40000.5, 2) == "40.000,50"
    assert formato_numero(950.12, 2) == "950,12"


def test_navegacion_entre_piezas(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "2026-12-14" / "eco-1.html")
    assert 'href="eco-2.html"' in html  # siguiente pieza


def test_minigrafico_aparece_si_el_dato_trae_serie(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    franja = html[html.index('class="datos"'):html.index("</section>")]
    dolar = franja[franja.index("Dólar"):]
    dolar = dolar[:dolar.index("</li>")]
    assert '<svg class="minigrafico' in dolar
    uf = franja[franja.index(">UF<"):]
    uf = uf[:uf.index("</li>")]
    assert "<svg" not in uf


def test_minutos_se_muestran_enteros_y_en_espanol(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    assert "0.5" not in html and "0,5 min" not in html
    emp2 = html[html.index("Título de prueba emp-2"):]
    assert "1 min de lectura" in emp2[:300]


def test_portada_tiene_seccion_startups_despues_de_emprendimiento(ediciones, salida):
    construir_sitio(ediciones, salida)
    html = leer(salida / "index.html")
    assert 'id="startups"' in html
    assert html.index('id="emprendimiento"') < html.index('id="startups"')
    assert (salida / "2026-12-14" / "sta-1.html").exists()
