"""Lectura de los datos curados, la misma para todos los notebooks.

Cada CSV se busca primero en data/curated y, si no está, se descarga del repositorio de GitHub.
Así los notebooks corren en cualquier computadora sin tener que bajar nada a mano.
"""
import os

import pandas as pd

# Carpeta de los CSV curados (data/curated, relativa a este archivo)
RUTA_CURADOS = os.path.join(os.path.dirname(__file__), "..", "data", "curated")
# Si un CSV no está localmente, se baja del repo público del proyecto
URL_DATOS = "https://raw.githubusercontent.com/Markitos26061/programar-en-era-de-IA/main/data/curated/"

# Las dos tablas más grandes se guardan comprimidas
COMPRIMIDOS = ["so_encuestas_2023_2026", "aidev_prs"]


def archivo(nombre):
    """Nombre del archivo de cada tabla, con la extensión que corresponde."""
    return nombre + (".csv.gz" if nombre in COMPRIMIDOS else ".csv")


def leer(nombre, **opciones):
    """Lee una tabla curada: de data/curated si está, si no del repo en GitHub.
    Las opciones se pasan tal cual a pd.read_csv."""
    local = os.path.join(RUTA_CURADOS, archivo(nombre))
    origen = local if os.path.exists(local) else URL_DATOS + archivo(nombre)
    opciones.setdefault("low_memory", False)
    return pd.read_csv(origen, **opciones)
