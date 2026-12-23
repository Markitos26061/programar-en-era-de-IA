import math

import pandas as pd
import pytest

from src.formato import cifras_publicadas, num, pct, tabla


@pytest.mark.parametrize("valor, decimales, esperado", [
    (2.085, 2, "2,09"),          # redondeo a mano, no al par
    (48.05, 1, "48,1"),
    (1234567.891, 1, "1.234.567,9"),
    (-20.19, 0, "−20"),          # signo menos tipográfico
    (-0.4, 0, "0"),              # no queda "−0"
    (6512.3, -2, "6.500"),       # decimales negativos: centenas
    (-2987, -2, "−3.000"),
])
def test_num(valor, decimales, esperado):
    assert num(valor, decimales) == esperado


def test_num_signo_y_faltantes():
    assert num(8.37, 0, signo=True) == "+8"
    assert num(0, 0, signo=True) == "0"
    assert num(math.nan) == "—"
    assert pct(14.93) == "14,9 %"


def test_tabla_formatea_por_tipo_de_columna():
    df = pd.DataFrame({"enteros": [85056, 2], "reales": [48.05, -3.25], "texto": ["a", None]})
    html = tabla(df).to_html()
    for celda in ["85.056", "48,1", "−3,3", "—", ">a<"]:
        assert celda in html


def test_tabla_con_signo_solo_en_las_columnas_pedidas():
    df = pd.DataFrame({"cambio": [6.9, -20.2], "nivel": [6.9, 61.6]})
    html = tabla(df, con_signo=["cambio"]).to_html()
    assert "+6,9" in html and "−20,2" in html and "+61,6" not in html


def test_cifras_publicadas_verifica_el_redondeo():
    cifras = cifras_publicadas([
        ("Uso de IA", "84 %", 83.9, "Tabla 1.1"),
        ("Puesto", "42.º", 42, "Tabla 2.2"),
        ("Crecimiento", "×2,5", 2.52, "Sección 2"),
        ("Cambio", "+8 %", 8.37, "Tabla 2.2"),
    ])
    assert list(cifras["Valor exacto"]) == ["83,90", "42", "2,52", "8,37"]


def test_cifras_publicadas_falla_si_no_coincide():
    with pytest.raises(ValueError):
        cifras_publicadas([("Aceptación máxima", "78 %", 78.54, "Sección 3")])


def test_cifras_publicadas_acepta_discrepancias_documentadas():
    cifras = cifras_publicadas([("Aceptación máxima", "78 %", 78.54, "Sección 3", "redondea a 79")])
    assert cifras.loc["Aceptación máxima", "Nota"] == "redondea a 79"
