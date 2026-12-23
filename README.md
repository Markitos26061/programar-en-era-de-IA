# Programar en la era de la IA generativa (2020–2026)

[![CI](https://github.com/Markitos26061/programar-en-era-de-IA/actions/workflows/ci.yml/badge.svg)](https://github.com/Markitos26061/programar-en-era-de-IA/actions/workflows/ci.yml)

¿Cómo está el mercado laboral para quienes empiezan a programar? ¿Qué pasa en Argentina? ¿Cuánto código hace la IA y cuánto se acepta? Este repositorio responde esas preguntas con datos abiertos de diez fuentes. Contiene la metodología completa, el código y los números del carrusel que publiqué en LinkedIn.

<!-- Agregar acá el link al post de LinkedIn cuando esté publicado. -->

En un podcast escuché cinco frases y quise ponerlas a prueba con datos:

| Frase                                       | ¿Se sostiene?                                                                                                                     | Dónde                                                       |
| ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| Hay más demanda laboral que nunca           | **No.** En cinco de los seis países hay menos avisos de software que antes de la pandemia                                         | [`02`](notebooks/02_mercado_laboral.ipynb), secciones 1 y 2 |
| Hay más programadores que nunca             | **Depende de cómo se mida.** Hay más personas ocupadas como desarrolladores y menos puestos en empresas de servicios informáticos | [`02`](notebooks/02_mercado_laboral.ipynb), sección 3       |
| Se usa más IA que nunca                     | **Sí**, pero el crecimiento se frena y baja la confianza                                                                          | [`01`](notebooks/01_adopcion_ia.ipynb)                      |
| Se escribe más código que nunca             | **Sí**, medido por actividad: más pushes en GitHub y muchos más PRs de agentes                                                   | [`03`](notebooks/03_codigo_ia.ipynb), secciones 1 y 2       |
| Hay más código basura: se aceptan menos PRs | **No.** La aceptación se mantiene, aunque que se acepte no prueba que sea bueno                                                   | [`03`](notebooks/03_codigo_ia.ipynb), secciones 3 a 6       |

![Desempleo según los años de experiencia, Stack Overflow 2024-2026](figures/fig_2_5_desempleo_experiencia.png)

## Hallazgos

1. **Hay menos demanda, no más.** En los seis países con datos, los avisos de software están entre un 60 % y un 71 % por debajo de su pico de 2022, y en cinco de ellos, por debajo de febrero de 2020. En EE.UU. el software quedó 42.º de 47 rubros: −20 %, contra +8 % del rubro típico.
2. **Hay más gente trabajando, pero la entrada se complicó.** Los desarrolladores ocupados en EE.UU. pasaron de 2,09 a 2,25 millones entre 2022 y 2025, aunque los puestos en empresas de servicios informáticos bajaron un 5,2 % desde 2023 y, desde agosto de 2023, crecen menos de lo que indicarían los avisos. En la encuesta de Stack Overflow (voluntaria y global), los que están sin empleo con 0 a 2 años de experiencia pasaron del 6,7 % al 14,9 % entre 2024 y 2026: 4 veces más que entre quienes tienen más de 21 años.
3. **Argentina está en pausa.** El empleo registrado en empresas de software sumó 65 mil puestos entre 2015 y 2025 y en 2026 se frenó (−549). Las empresas que planean reducir personal pasaron del 7 % al 33 % en seis meses.
4. **Se usa más IA, pero con menos entusiasmo.** El uso pasó del 44 % al 84 % entre 2023 y 2026. Entre quienes la usan, los que están a favor de usarla en su trabajo bajaron del 85 % al 73 % entre 2023 y 2025, y los que desconfían de sus resultados subieron del 24 % al 37 %. No se explica por la edad, la experiencia ni la región de quienes contestan: con la composición de 2023 da casi lo mismo.
5. **Más código que nunca, y se acepta igual.**
   - Desde mayo de 2025 los PRs que abren los agentes de IA se multiplicaron por 21, hasta 52.957 por día en marzo de 2026.
   - Los pushes en GitHub son 5 veces los de 2020.
   - Aun así, desde mayo de 2025 se acepta entre el 68,2 % y el 78,5 % de los PRs de agentes (cerrados, en repositorios con más de 100 estrellas), aunque la mitad de los aceptados no tiene ninguna revisión registrada.
   - Con las características de un PR, el mejor modelo apenas anticipa si se acepta: balanced accuracy de 0,64, donde 0,5 es adivinar.

![Uso, postura y confianza en la IA, Stack Overflow 2023-2026](figures/fig_1_4_uso_postura_confianza.png)

## Notebooks

| Notebook                                                   | Qué responde                                                                                                                              |
| ---------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| [`00_curacion`](notebooks/00_curacion.ipynb)               | Las decisiones de curación de cada fuente y la revisión de las 13 tablas curadas. El código está en [`src/curacion.py`](src/curacion.py). |
| [`01_adopcion_ia`](notebooks/01_adopcion_ia.ipynb)         | Quién usa IA para programar, cuánto confía y si la ve como una amenaza (Stack Overflow, 2023-2026).                                       |
| [`02_mercado_laboral`](notebooks/02_mercado_laboral.ipynb) | Avisos de empleo en seis países, empleo en EE.UU., desempleo según la experiencia y Argentina.                                            |
| [`03_codigo_ia`](notebooks/03_codigo_ia.ipynb)             | Actividad en GitHub, PRs de agentes de IA y su aceptación, capacidad de los modelos para programar.                                       |
| [`04_modelos`](notebooks/04_modelos.ipynb)                 | Tendencias antes y después de ChatGPT, cruce de avisos y empleo, y clasificación de PRs aceptados.                                        |

Los notebooks de análisis (01 a 04) empiezan con sus hallazgos y terminan con lo que sus datos no permiten afirmar. Los notebooks 01 a 03 cierran con una tabla que verifica, con un `assert`, cada número del carrusel. Si GitHub no muestra bien algún notebook, se puede abrir en [nbviewer](https://nbviewer.org/github/Markitos26061/programar-en-era-de-IA/tree/main/notebooks/).

## Fuentes

| Fuente                                                                                 | Qué mide                                                                                                         | Período usado         | Licencia            |
| -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | --------------------- | ------------------- |
| [Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker)                | Avisos publicados por rubro, desestacionalizados, índice 1-feb-2020 = 100 (descarga del 12-dic-2026)             | feb-2020 a oct-2026   | CC BY 4.0           |
| [BLS, Current Population Survey (tabla 11b)](https://www.bls.gov/cps/tables.htm)       | Personas ocupadas como desarrolladores de software en EE.UU., promedio anual                                     | 2022 a 2025, sin 2024 | Dominio público     |
| [FRED, CES6054150001](https://fred.stlouisfed.org/series/CES6054150001)                | Puestos en empresas de servicios de diseño de sistemas informáticos de EE.UU., mensual                           | ene-2018 a oct-2026   | Dominio público     |
| [Stack Overflow Developer Survey](https://survey.stackoverflow.co/)                    | Uso de IA, confianza, postura y situación laboral (unas 227 mil respuestas)                                      | 2023 a 2026           | ODbL                |
| [CESSI / OPSSI](https://www.cessi.org.ar/opssi)                                        | Empleo registrado en empresas de software de Argentina, planes de personal y exportaciones (reporte de oct-2026) | 2015 a 2.º trim. 2026 | Uso con cita        |
| [AIDev](https://huggingface.co/datasets/hao-li/AIDev-7.6M)                             | Pull requests abiertos por seis agentes de IA en GitHub                                                          | dic-2024 a mar-2026   | CC BY 4.0           |
| [GitHub Innovation Graph](https://github.com/github/innovationgraph)                   | Cuentas y pushes por país y trimestre                                                                            | 2020 a 2.º trim. 2026 | CC0                 |
| [Epoch AI](https://epoch.ai/benchmarks/use-this-data)                                  | Rendimiento de los modelos en benchmarks de programación (METR, SWE-bench Verified)                              | 2022 a 2026           | CC BY 4.0           |
| [AIGCodeSet](https://huggingface.co/datasets/basakdemirok/AIGCodeSet)                  | Programas en Python escritos por personas y por IA para los mismos ejercicios                                    | —                     | CDLA-Permissive 2.0 |
| [Stack Exchange Data Explorer](https://data.stackexchange.com/stackoverflow/query/new) | Preguntas nuevas por mes en Stack Overflow                                                                       | jul-2008 a oct-2026   | CC BY-SA            |

El detalle de cada tabla curada (unidad, columnas, cuidados al leerla y cómo rehacerla) está en [`data/README.md`](data/README.md).

## Metodología

1. **Curación** ([`00_curacion`](notebooks/00_curacion.ipynb), [`src/curacion.py`](src/curacion.py)). Cada fuente se reduce a las filas y columnas que responden alguna pregunta y se lleva a un formato común.
   - Las cuatro encuestas de Stack Overflow se armonizan (preguntas que cambiaron de nombre o de opciones).
   - Los PRs de AIDev se resumen con DuckDB, sin cargar en memoria archivos de 6 y 12 GB.
   - Las series se llevan a la misma unidad de tiempo, sin meses incompletos.
   - No se inventan ni se rellenan valores.
2. **Mes de referencia.** Los números de Indeed se fijan en octubre de 2026, el mes del carrusel, para que no cambien con cada descarga.
3. **Comparabilidad** ([`01`](notebooks/01_adopcion_ia.ipynb)). Antes de comparar años de la encuesta se controlan el abandono y la composición por edad, experiencia y región de quienes responden.
4. **Descomposición** ([`03`](notebooks/03_codigo_ia.ipynb), sección 4). La suba de la aceptación de PRs se separa en tres partes: mejora de cada agente, cambio de mezcla y entrada de agentes nuevos (_shift-share_). Se informa con tres juegos de pesos. La aceptación mensual se comprueba con una ventana fija de cierre.
5. **Modelos descriptivos** ([`04`](notebooks/04_modelos.ipynb), Parte A).
   - Rectas antes y después de ChatGPT, con una búsqueda del mejor punto de corte.
   - Una regla "avisos → crecimiento del empleo" aprendida con los meses de antes y aplicada a los de después.
   - No estiman causas.
6. **Clasificación** ([`04`](notebooks/04_modelos.ipynb), Parte B).
   - Train y test se separan primero, por repositorio (o por ejercicio).
   - Los hiperparámetros se ajustan solo en train, con `GridSearchCV` y `GroupKFold` dentro de un `Pipeline`.
   - El modelo se elige por validación cruzada frente a dos baselines y se evalúa una sola vez en test, con un intervalo de confianza por repositorio.
   - Robustez: umbral, variables conocidas al abrir el PR, curva de aprendizaje y otras 9 muestras.
   - La versión original de este trabajo elegía el modelo mirando el test; los docentes lo marcaron y acá está corregido.

## Qué no dicen estos datos

- **Un aviso no es una contratación.** Indeed mide cuántos avisos se publican, en seis países desarrollados.
- **La encuesta de Stack Overflow es voluntaria.** Responde sobre todo gente de Europa y América del Norte, y cada año responden menos juniors. Sirve para comparar grupos y años dentro de la encuesta, no como estadística oficial.
- **CESSI mide otra cosa.** Cuenta solo el empleo registrado en empresas de software de Argentina: sin freelancers ni quienes trabajan para el exterior. El 4.º trimestre de 2025 es un cálculo, no un dato publicado.
- **Que un PR se acepte no prueba que el código sea bueno.** AIDev suma agentes a medida que se lanzan, así que parte de su crecimiento es cobertura.
- **Coincidir con el lanzamiento de una IA no prueba que la IA sea la causa.** En los mismos años hubo suba de tasas y despidos en las tecnológicas, y los mejores puntos de corte de las tendencias no caen justo en ChatGPT.

## Cómo reproducirlo

```bash
git clone https://github.com/Markitos26061/programar-en-era-de-IA.git
cd programar-en-era-de-IA
pip install -r requirements.txt
pytest                      # tests de src/
jupyter notebook notebooks/
```

- **Datos:** los notebooks 01 a 04 leen las tablas de `data/curated` y corren en cualquier orden. El 04 tarda unos 5 minutos en una computadora de 2 núcleos.
- **Figuras:** se generan con la fuente Inter si está instalada y, si no, con DejaVu Sans.
- **Integración continua:** cada push corre los tests y ejecuta los notebooks 01 a 03 ([CI](.github/workflows/ci.yml)). Si un número del carrusel cambia, el check falla.
- **Datos crudos:** para rehacer la curación, ver [`data/README.md`](data/README.md).

```
├── data/
│   ├── curated/      13 tablas curadas (CSV)
│   └── README.md     diccionario de datos y cómo rehacer la curación
├── notebooks/        00 a 04
├── src/
│   ├── curacion.py   de los datos crudos a las tablas curadas
│   ├── datos.py      lectura de las tablas curadas
│   ├── formato.py    números en castellano, tablas y verificación de cifras publicadas
│   └── graficos.py   estilo, colores y guardado de figuras
├── tests/            pytest
├── figures/          las figuras de los notebooks, numeradas como en el texto
└── requirements.txt
```

## Trazabilidad: del carrusel a los notebooks

| Página del carrusel | Cifra                                                                                                                                                                             | Dónde se calcula             |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------- |
| 2                   | Avisos de software en oct-2026: EE.UU. 80, Canadá 77, Reino Unido 61, Australia 107, Alemania 48, Francia 52                                                                      | `02`, Tabla 2.1              |
| 2                   | Desarrolladores ocupados en EE.UU.: 2,09 → 2,25 millones (2022-2025)                                                                                                              | `02`, Tabla 2.4              |
| 3                   | Software 42.º de 47 en EE.UU. (−20 %), rubro típico +8 %; puestos en los otros cinco países                                                                                       | `02`, Tabla 2.2              |
| 4                   | Sin empleo: 0 a 2 años 6,7 % → 14,9 %; más de 21 años 2,3 % → 3,7 %; brecha 2,9 → 4 veces                                                                                         | `02`, Tabla 2.5 y sección 4  |
| 5                   | +65 mil puestos (2015-2025); 163,3 → 162,7 mil (−549, −0,3 %); reducir personal 7 % → 33 %; exportaciones USD 2.967 millones                                                      | `02`, sección 5 y Tabla 2.6  |
| 6                   | Uso de IA 44 % → 84 %; a favor 85 % → 73 % (62 % en 2026); desconfía 24,4 % → 37,3 % (24,3 % en una página: la suma de dos respuestas redondeadas); 48 % confía si puede verificar, 7 % para decisiones importantes                                 | `01`, Tablas 1.1, 1.7 y 1.10 |
| 7                   | 67 → 52.957 PRs por día; ×21 desde mayo de 2025; un PR cada 1,6 segundos; pushes ×5 (índice 504); Argentina 2,3 → 4,7 millones                                                    | `03`, secciones 1 y 2        |
| 8                   | Aceptación desde mayo de 2025 entre 68 % y 78 % (el máximo exacto es 78,5 %); por estrellas 81,5 / 76,8 / 71,7 / 58,5 %; 51,5 % cerrado en menos de una hora; 50,9 % sin revisión | `03`, secciones 3 y 6        |

La lista completa, con el valor exacto de cada cifra, está al final de los notebooks 01, 02 y 03.

## Uso de IA

Este proyecto lo hice trabajando con Claude (Anthropic) como asistente de programación y de análisis. Lo dirigí de punta a punta: definí qué investigar y cómo hacerlo, y revisé cada resultado antes de darlo por bueno.

**Mi parte**

- Las preguntas y el enfoque: contrastar con datos frases de un podcast y sumar la mirada argentina.
- Qué fuentes entran: solo las que aportan datos que ninguna otra cubre.
- Las decisiones de análisis, entre ellas corregir el procedimiento de machine learning según la devolución de los docentes: split primero, ajuste con validación cruzada y test una sola vez.
- Fijar octubre de 2026 como mes de referencia, para que el repo coincida con el carrusel.
- El formato: investigación y no tutorial, sin gráficos interactivos y con trazabilidad de cada número publicado.
- Las interpretaciones: las celdas **Lectura** salen de lo que escribí en el trabajo original y en el carrusel.
- La revisión: leí los notebooks completos, pedí cambios y decidí qué quedaba y qué no.

**La parte de la IA**

- Implementó el código (curación, notebooks, tests y módulos de `src/`) a partir de esas decisiones, y redactó los pies de figuras y tablas.
- Propuso el diseño de las figuras.
- Ayudó a buscar y verificar fuentes.
- Hizo una auditoría con agentes revisores (científico de datos, editor, verificador de datos, ingeniero de software y reclutador). Esa auditoría encontró errores que se corrigieron antes de publicar, por ejemplo una descomposición mal normalizada y afirmaciones que iban más allá de los datos.

**Cómo se controla**

- Cada notebook se ejecuta completo de arriba hacia abajo.
- Cada cifra publicada se verifica con un `assert`; las dos que el carrusel redondeó distinto quedan documentadas con una nota.
- Los tests y los notebooks 01 a 03 corren en GitHub Actions en cada push a `main` y en cada pull request.
- Los textos solo usan números que aparecen en una tabla o un print del notebook.

## Licencia y cita

- **Código:** licencia [MIT](LICENSE).
- **Datos:** las tablas curadas conservan la licencia de su fuente (ver la tabla de fuentes). Indeed, AIDev y Epoch piden citar la fuente original.
- **Cita:** [`CITATION.cff`](CITATION.cff).

**Autor:** Marcos San Román · estudiante avanzado de la Tecnicatura en Tecnologías de la Programación (UPSO), busco mi primer rol como desarrollador junior (Python / JavaScript) · [github.com/Markitos26061](https://github.com/Markitos26061)

---

## English summary

**Programming in the age of generative AI (2020–2026).** This repository holds the data, code and method behind a LinkedIn carousel on the job market for programmers. It tests five claims from a podcast against ten open data sources: Indeed, BLS, FRED, the Stack Overflow Developer Survey, CESSI (Argentina), AIDev, GitHub Innovation Graph, Epoch AI, AIGCodeSet and Stack Exchange.

- **Fewer job postings, not more.** Software postings are 60–71 % below their 2022 peak in six countries. In the US, software ranks 42nd of 47 occupations (−20 % since February 2020).
- **More people employed, a harder entry.**
  - US software developers employed rose from 2.09 to 2.25 million between 2022 and 2025.
  - Jobs at computer systems design firms fell 5.2 % from their 2023 peak.
  - Among survey respondents with 0–2 years of experience, unemployment rose from 6.7 % to 14.9 % between 2024 and 2026.
- **AI use up, enthusiasm down.** AI use grew from 44 % to 84 % (2023–2026). Among users, favorable views fell from 85 % to 73 % (2023–2025), and this is not explained by respondents' age, experience or region.
- **More code, same acceptance.**
  - Pull requests opened by AI agents grew 21-fold since May 2025, to 52,957 per day in March 2026.
  - Since May 2025, 68.2–78.5 % of closed agent PRs in repositories with 100+ stars get merged, and half of the merged ones have no recorded review.
- **Models.** Predicting whether a PR gets merged reaches 0.64 balanced accuracy. The model was selected by grouped cross-validation and evaluated once on the test set.

The notebooks are in Spanish. Each opens with its findings and closes with its limitations.
