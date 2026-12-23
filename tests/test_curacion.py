import pandas as pd
import pytest

from src import curacion


def test_anios_a_numero():
    serie = pd.Series(["Less than 1 year", "More than 50 years", "7", None])
    resultado = curacion.anios_a_numero(serie)
    assert resultado.iloc[:3].tolist() == [0.5, 51.0, 7.0]
    assert pd.isna(resultado.iloc[3])


@pytest.mark.parametrize("titulo, esperado", [
    ("feat: add login page", "feat"),
    ("[fix] crash on startup", "fix"),
    ("Fix typo in README", "fix"),
    ("Add support for Python 3.13", "feat"),
    ("Update dependencies", "refactor"),
    ("Remove unused imports", "chore"),
    ("WIP", "otro"),
])
def test_tipo_de_tarea(titulo, esperado):
    assert curacion.tipo_de_tarea(titulo) == esperado


def test_tablas_manuales():
    empleo = curacion.curar_cessi_empleo()
    trimestres = empleo.set_index("periodo")["puestos"]
    assert trimestres["2025-T4"] - trimestres["2026-T2"] == 549   # baja informada por CESSI
    expectativas = curacion.curar_cessi_expectativas()
    assert expectativas.groupby("relevamiento")["pct_empresas"].sum().between(99, 101).all()
    assert curacion.curar_bls()["anio"].tolist() == [2022, 2023, 2024, 2025]


def test_cada_fuente_tiene_su_funcion():
    tablas = {nombre for fuente in curacion.FUENTES.values() for nombre in fuente}
    assert len(tablas) + len(curacion.MANUALES) == 13
