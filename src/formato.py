"""Números con formato en castellano (coma decimal, punto de miles), como en el carrusel."""
import numbers
import platform
from decimal import ROUND_HALF_UP, Decimal

import numpy as np
import pandas as pd


def num(valor, decimales=0, signo=False):
    """Redondea como se hace a mano (2,085 → 2,09) y usa el signo menos tipográfico."""
    if pd.isna(valor):
        return "—"
    redondeado = Decimal(str(valor)).quantize(Decimal(1).scaleb(-decimales), rounding=ROUND_HALF_UP)
    if decimales < 0:   # redondeo a decenas, centenas...
        redondeado, decimales = Decimal(int(redondeado)), 0
    texto = f"{abs(redondeado):,.{decimales}f}".replace(",", "@").replace(".", ",").replace("@", ".")
    if redondeado < 0:
        return "−" + texto
    return ("+" if signo and redondeado > 0 else "") + texto


def pct(valor, decimales=1, signo=False):
    return f"{num(valor, decimales, signo)} %"


def tabla(df, decimales=1, con_signo=()):
    """DataFrame con el mismo formato que los prints: coma decimal, punto de miles y signo menos tipográfico.
    Las columnas enteras van sin decimales; las de texto quedan como están. Las de con_signo llevan + en los positivos."""
    def formato(dec, signo):
        def aplicar(valor):
            if pd.isna(valor):
                return "—"
            if isinstance(valor, numbers.Real) and not isinstance(valor, (bool, np.bool_)):
                return num(valor, dec, signo=signo)
            return valor
        return aplicar
    columnas = {c: formato(0 if pd.api.types.is_integer_dtype(df[c]) else decimales, c in con_signo) for c in df.columns}
    return df.style.format(columnas)


def versiones():
    import matplotlib
    import numpy
    import sklearn
    print(f"Python {platform.python_version()} · pandas {pd.__version__} · numpy {numpy.__version__} · "
          f"matplotlib {matplotlib.__version__} · scikit-learn {sklearn.__version__}")


def cifras_publicadas(filas):
    """Tabla de cifras del carrusel. Cada fila: (cifra, publicado, valor exacto, fuente[, nota]).
    Verifica que lo publicado sea el valor exacto redondeado a los decimales con que se publicó.
    Las filas con nota quedan documentadas sin verificar (por ejemplo, un redondeo distinto)."""
    registros = []
    for fila in filas:
        cifra, publicado, valor, fuente, nota = (*fila, "")[:5]
        texto = publicado.split()[0].lstrip("+×").rstrip(".º")
        decimales = len(texto.split(",")[1]) if "," in texto else 0
        coincide = num(valor, decimales) == texto
        if not (coincide or nota):
            raise ValueError(f"{cifra}: publicado {publicado}, calculado {num(valor, decimales)}")
        registros.append({"Cifra": cifra, "Publicado": publicado, "Valor exacto": num(valor, 0 if float(valor).is_integer() else 2),
                          "Fuente": fuente, "Nota": nota or "—"})
    return pd.DataFrame(registros).set_index("Cifra")
