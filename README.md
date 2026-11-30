# Programar en la era de la IA

Proyecto final de **Elementos de Aprendizaje de Máquina y Big Data**: Tecnicatura Universitaria en Tecnologías de la Programación, Universidad Provincial del Sudoeste (UPSO), 2026.

**Autor:** Marcos San Román

> Trabajo en curso.

## De qué trata

Un análisis mundial, con datos públicos, de cómo la inteligencia artificial está cambiando el trabajo de programar. Se organiza en tres ejes:

1. **Adopción:** quiénes usan IA para programar, cuánto y con cuánta confianza (encuestas de Stack Overflow 2023–2026).
2. **Ecosistema y empleo:** qué pasó con la actividad en GitHub, las preguntas en Stack Overflow y los avisos de trabajo de software antes y después de ChatGPT.
3. **Calidad:** qué se acepta del código que proponen los agentes de IA y si se puede distinguir el código escrito por IA del escrito por personas.

## Estructura

```
Proyecto_final_SanRoman.ipynb   notebook único (curación, análisis y modelos)
data/curated/                   datos ya curados, una tabla por fuente
```

El notebook lee los CSV de `data/curated/`. Si no los encuentra en la carpeta, los descarga de este repositorio, así que se puede ejecutar de punta a punta sin bajar nada a mano. La curación desde los datos crudos se puede repetir poniendo `REHACER_CURACION = True`. Para eso hay que descargar antes las fuentes originales en `data/raw/`.

`so_encuestas_2023_2026.csv.gz` y `aidev_prs.csv.gz` están comprimidos porque pesan unos 50 MB cada uno sin comprimir. pandas los lee igual que un CSV.

## Fuentes y licencias

Los archivos de `data/curated/` son **versiones derivadas** (filtradas, armonizadas y agregadas) de las siguientes fuentes. Cada uno mantiene la licencia de su fuente original.

| Archivo | Fuente | Licencia |
|---|---|---|
| `so_encuestas_2023_2026.csv.gz` | [Stack Overflow Developer Survey](https://survey.stackoverflow.co/) 2023, 2024, 2025 y 2026 | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (contenidos: DbCL 1.0) |
| `so_preguntas_mensuales.csv` | [Stack Exchange Data Explorer](https://data.stackexchange.com/): preguntas por mes en Stack Overflow | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `github_paises_trimestral.csv` | [GitHub Innovation Graph](https://github.com/github/innovationgraph) | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| `indeed_sectores_mensual.csv`, `indeed_ia_mensual.csv` | [Indeed Hiring Lab: Job Postings Tracker](https://github.com/hiring-lab/job_postings_tracker) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `fred_empleo_software.csv` | [FRED, serie CES6054150001](https://fred.stlouisfed.org/series/CES6054150001) (U.S. Bureau of Labor Statistics) | Dominio público (BLS) |
| `aidev_prs.csv.gz`, `aidev_mensual.csv` | [AIDev v5 (AIDev-7.6M)](https://huggingface.co/datasets/hao-li/AIDev-7.6M) (Li et al., *AIDev: Studying AI Coding Agents on GitHub*) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `aigcodeset.csv` | [AIGCodeSet](https://huggingface.co/datasets/basakdemirok/AIGCodeSet) (Demirok y Kutlu, 2024) | [CDLA-Permissive 2.0](https://cdla.dev/permissive-2-0/) |
| `epoch_capacidad_ia.csv` | [Epoch AI: Benchmarking Hub](https://epoch.ai/data) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

Por la condición *share-alike* de ODbL y CC BY-SA, los archivos derivados de Stack Overflow y Stack Exchange se publican bajo esas mismas licencias.

## Uso de inteligencia artificial

Este trabajo se hizo con asistencia de IA (Claude) para escribir parte del código de la curación de datos, y para revisar la metodología. Las preguntas, las decisiones de análisis y las conclusiones son del autor. El detalle está en el informe.
