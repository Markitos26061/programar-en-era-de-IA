# Datos

`curated/` tiene un CSV por tabla, ya listo para analizar. Los genera el notebook `notebooks/00_curacion.ipynb`. Los datos crudos no se suben al repo porque pesan varios GB: cada uno se baja de su fuente (ver al final).

## Tablas curadas

| Archivo | Fuente | Cada fila es | Período | Columnas principales |
| --- | --- | --- | --- | --- |
| `so_encuestas_2023_2026.csv.gz` | Encuestas de Stack Overflow | Una persona que respondió | 2023 a 2026 | `anio`, `uso_ia`, `confianza_ia`, `sentimiento_ia`, `amenaza_ia`, `situacion_laboral`, `experiencia_profesional`, `tramo_experiencia`, `region` |
| `aidev_mensual.csv` | AIDev (todos los repositorios) | Un mes y un agente | dic-2024 a mar-2026 | `mes`, `agente`, `prs`, `dias_con_datos`, `prs_por_dia`, `pct_aceptados` |
| `aidev_prs.csv.gz` | AIDev (repos con más de 100 estrellas, PRs cerrados) | Un pull request | dic-2024 a mar-2026 | `aceptado`, `agente`, `tipo_tarea`, `archivos`, `lineas_agregadas`, `estrellas_repo`, `tuvo_revision`, `horas_hasta_cierre`, `repo_id` |
| `aigcodeset.csv` | AIGCodeSet | Un programa en Python | — | `es_ia`, `modelo`, `problema`, `codigo`, `lineas_codigo`, `comentarios`, `funciones` |
| `indeed_sectores_mensual.csv` | Indeed Hiring Lab (descarga del 12-dic-2026) | Un país, un mes y un sector | feb-2020 a nov-2026 (los notebooks usan hasta oct-2026) | `pais`, `mes`, `sector`, `indice_avisos` (1-feb-2020 = 100), `es_software` |
| `github_paises_trimestral.csv` | GitHub Innovation Graph | Un país en un trimestre | 2020 a 2.º trim. 2026 | `pais_iso2`, `anio`, `trimestre`, `cuentas`, `pushes`, `region` |
| `so_preguntas_mensuales.csv` | Stack Exchange Data Explorer | Un mes | jul-2008 a oct-2026 | `mes`, `preguntas` |
| `fred_empleo_software.csv` | FRED, serie CES6054150001 | Un mes | ene-2018 a oct-2026 | `mes`, `empleos_miles` |
| `epoch_capacidad_ia.csv` | Epoch AI | Un modelo en un benchmark | nov-2019 a jun-2026 | `modelo`, `fecha_lanzamiento`, `benchmark`, `valor` |
| `cessi_empleo.csv` | CESSI / OPSSI, reporte de oct-2026 (a mano) | Un año o un trimestre | 2015 a 2.º trim. 2026 | `periodo`, `tipo`, `puestos` |
| `cessi_expectativas.csv` | CESSI / OPSSI, reporte de oct-2026 (a mano) | Un relevamiento y una respuesta | feb y ago 2026 | `relevamiento`, `plan`, `pct_empresas` |
| `cessi_exportaciones.csv` | CESSI / OPSSI, reporte de oct-2026 (a mano) | Un período | 12 meses a oct-2026 | `periodo`, `exportaciones_musd` |
| `bls_desarrolladores.csv` | BLS, Current Population Survey, tabla 11b (a mano) | Un año | 2022 a 2025 | `anio`, `ocupados_miles`, `nota` |

## Cuidados al leerlas

- **Códigos de país:** el de Namibia es `NA` y pandas lo toma como dato faltante. Por eso las tablas con códigos de país se leen con `keep_default_na=False`.
- **Archivos comprimidos:** la encuesta y los PRs de AIDev están en `.csv.gz` por su tamaño. `pandas.read_csv` los lee sin pasos extra.
- **Avisos no son contrataciones:** Indeed mide cuántos avisos se publican, no cuánta gente se contrata.
- **AIDev:**
  - Cuenta los PRs que se pueden atribuir a un agente.
  - Su cobertura crece a medida que salen agentes nuevos; Codex y Copilot aparecen en mayo de 2025.
- **CESSI:**
  - Cuenta solo el empleo registrado en empresas de software.
  - El 4.º trimestre de 2025 está calculado: 2.º trimestre de 2026 + la baja de 549 puestos que informa el reporte.

## Cómo rehacer la curación

Hay que bajar los datos crudos a `data/raw/` con esta estructura, poner la fuente en la lista `REHACER` del notebook `00_curacion` y correrlo. El código de cada fuente está en `src/curacion.py`.

| Carpeta en `data/raw/` | Qué va | De dónde |
| --- | --- | --- |
| `stackoverflow_survey/` | `results_2023.csv` a `results_2026.csv` (el `survey_results_public.csv` de cada año, renombrado) | https://survey.stackoverflow.co/ |
| `aidev_v5/` | `all_pull_request.parquet`, `pull_request.parquet`, `pr_commit_details.parquet`, `pr_reviews.parquet`, `repository.parquet` | https://huggingface.co/datasets/hao-li/AIDev-7.6M |
| `aigcodeset/` | `all_data_with_ada_embeddings_will_be_splitted_into_train_test_set.csv` | https://huggingface.co/datasets/basakdemirok/AIGCodeSet |
| `indeed/` | `job_postings_by_sector_{US,GB,CA,AU,DE,FR}.csv` | https://github.com/hiring-lab/job_postings_tracker |
| `innovation_graph/` | `developers.csv` y `git_pushes.csv` | https://github.com/github/innovationgraph (carpeta `data`) |
| `otros/` | `so_preguntas_mensuales_SEDE.csv`: preguntas por mes, con columnas `Anio`, `Mes` y `Preguntas` | Consulta en https://data.stackexchange.com/stackoverflow/query/new |
| `otros/` | `fred_CES6054150001.csv` | https://fred.stlouisfed.org/series/CES6054150001 |
| `otros/epoch/` | `swe_bench_verified.csv` y `metr_time_horizons_external.csv` | https://epoch.ai/benchmarks/use-this-data |

CESSI y BLS no tienen carpeta: sus valores están escritos en [`src/curacion.py`](../src/curacion.py) (funciones `curar_cessi_*` y `curar_bls`), con su origen.
