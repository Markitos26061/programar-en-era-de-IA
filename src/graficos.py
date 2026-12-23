"""Estilo de los gráficos, el mismo en todos los notebooks."""
import os
import textwrap

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

RUTA_FIGURAS = os.path.join(os.path.dirname(__file__), "..", "figures")
AUTOR = "Marcos San Román"
CHATGPT = pd.Timestamp("2022-11-30")

# Paleta: un solo color de acento para lo que importa y grises para el contexto
ACENTO = "#D2482D"
CONTEXTO_OSCURO = "#8a7e68"
CONTEXTO = "#d6cab3"
TEXTO = "#1f1d1a"
TEXTO_SUAVE = "#6f695e"
GRILLA = "#e2d8c6"
AZUL = "#2F6E8F"

# Escala secuencial para los años de la encuesta (de claro a oscuro), la única excepción a la paleta de arriba
COLORES_ANIO = {2023: "#c6dbef", 2024: "#9ecae1", 2025: "#4292c6", 2026: "#08519c"}

# Los seis países de Indeed, con los mismos nombres y colores que el carrusel
NOMBRES_PAIS = {"US": "EE.UU.", "CA": "Canadá", "GB": "Reino Unido",
                "AU": "Australia", "DE": "Alemania", "FR": "Francia"}
COLORES_PAIS = {"US": "#D2482D", "CA": "#7A4E3A", "GB": "#2F6E8F",
                "AU": "#C08A1E", "DE": "#1f1d1a", "FR": "#5F8A4E"}


# Las figuras publicadas usan Inter; si no está instalada, DejaVu Sans (viene con matplotlib)
FUENTE = "Inter" if "Inter" in {f.name for f in font_manager.fontManager.ttflist} else "DejaVu Sans"
CARACTERES_POR_PULGADA = 9.5 if FUENTE == "Inter" else 8.5   # para cortar títulos sin que se salgan


def aplicar_estilo():
    plt.rcParams.update({
        "font.family": FUENTE,
        "figure.dpi": 110,
        "figure.facecolor": "white",
        "font.size": 10,
        "axes.edgecolor": TEXTO_SUAVE,
        "axes.labelcolor": TEXTO_SUAVE,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": GRILLA,
        "grid.linewidth": 0.8,
        "xtick.color": TEXTO_SUAVE,
        "ytick.color": TEXTO_SUAVE,
        "legend.frameon": False,
    })


def encabezar(fig, titulo, subtitulo, fuente):
    """Título que dice la conclusión, subtítulo con qué se mide y pie con la fuente."""
    alto, ancho = fig.get_figheight(), fig.get_figwidth()
    titulo = textwrap.fill(titulo, int(ancho * CARACTERES_POR_PULGADA))
    subtitulo = textwrap.fill(subtitulo, int(ancho * CARACTERES_POR_PULGADA * 1.37))
    lineas_titulo, lineas_sub = titulo.count("\n") + 1, subtitulo.count("\n") + 1
    fig.text(0.01, 1 - 0.10 / alto, titulo, ha="left", va="top", fontsize=13.5,
             fontweight="bold", color=TEXTO)
    fig.text(0.01, 1 - (0.14 + 0.26 * lineas_titulo) / alto, subtitulo, ha="left", va="top",
             fontsize=10, color=TEXTO_SUAVE)
    fig.text(0.01, 0.06 / alto, textwrap.fill(f"Fuente: {fuente} · {AUTOR}", int(ancho * CARACTERES_POR_PULGADA * 1.6)),
             ha="left", va="bottom", fontsize=8, color=TEXTO_SUAVE)
    arriba = (0.30 + 0.26 * lineas_titulo + 0.19 * lineas_sub) / alto
    fig.tight_layout(rect=(0, 0.32 / alto, 1, 1 - arriba))


def marcar_fecha(ax, fecha, texto, y=0.97):
    """Línea vertical punteada con un rótulo arriba (y en fracción del alto del eje)."""
    ax.axvline(fecha, color=TEXTO, linestyle=":", linewidth=1.2)
    ax.text(fecha, y, f" {texto}", transform=ax.get_xaxis_transform(), fontsize=8.5,
            color=TEXTO, va="top")


def marcar_chatgpt(ax, y=0.97):
    marcar_fecha(ax, CHATGPT, "ChatGPT", y)


def etiquetar_final(ax, x, valores, colores, textos, separacion):
    """Etiqueta cada serie al final de su línea, separando las que quedarían encimadas."""
    orden = sorted(valores, key=valores.get)
    posiciones, ultima = {}, None
    for clave in orden:
        y = valores[clave] if ultima is None else max(valores[clave], ultima + separacion)
        posiciones[clave], ultima = y, y
    for clave, y in posiciones.items():
        ax.annotate(textos[clave], (x, valores[clave]), xytext=(x, y), textcoords="data",
                    fontsize=9, fontweight="bold", color=colores[clave], va="center",
                    xycoords="data", annotation_clip=False)


MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def fechas_mensuales(ax, cada=2):
    """Eje de fechas con meses en castellano (may-25), uno cada `cada` meses."""
    import matplotlib.dates as mdates
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=range(1, 13, cada)))
    ax.xaxis.set_major_formatter(lambda x, _: f"{MESES[mdates.num2date(x).month - 1]}-{mdates.num2date(x):%y}")


def mes_corto(fecha):
    """feb-22: el mismo formato que el eje de fechas."""
    return f"{MESES[fecha.month - 1]}-{fecha:%y}"


def mes_largo(fecha):
    """feb-2022."""
    return f"{MESES[fecha.month - 1]}-{fecha:%Y}"


def trimestre(periodo):
    """3.er trim. 2024: el formato de los textos para un pd.Period trimestral."""
    orden = {1: "1.er", 2: "2.º", 3: "3.er", 4: "4.º"}[periodo.quarter]
    return f"{orden} trim. {periodo.year}"


def eje_num(ax, eje="y", decimales=0):
    """Marcas del eje con coma decimal y punto de miles."""
    from .formato import num
    getattr(ax, f"{eje}axis").set_major_formatter(lambda v, _: num(v, decimales))


def guardar(fig, nombre):
    """Guarda la figura en figures/ como PNG."""
    os.makedirs(RUTA_FIGURAS, exist_ok=True)
    fig.savefig(os.path.join(RUTA_FIGURAS, nombre + ".png"), dpi=150, bbox_inches="tight")
