"""Curación: de los datos crudos (data/raw) a las tablas de data/curated.

Cada función curar_* lee los archivos crudos de una fuente y devuelve una tabla lista para guardar.
Las decisiones de cada fuente están explicadas en notebooks/00_curacion.ipynb, que es el que ejecuta
este módulo. Los datos de CESSI y BLS no tienen archivo crudo: se publican en reportes y sus valores
están escritos acá, con su origen.
"""
import functools
import re

import numpy as np
import pandas as pd

def anios_a_numero(serie):
    """Convierte años guardados como texto a número."""
    serie = serie.astype("string").replace({"Less than 1 year": "0.5", "More than 50 years": "51"})
    return pd.to_numeric(serie, errors="coerce")


# Tabla pública con todos los países: nombre, código de 2 letras, región y subregión de la ONU
URL_PAISES_ISO = "https://raw.githubusercontent.com/lukes/ISO-3166-Countries-with-Regional-Codes/master/all/all.csv"

# Nombre del país en la encuesta → nombre oficial en la tabla ISO.
# Si no coinciden exacto, el país se queda sin región.
CORRECCION_PAISES = {
    "Bolivia": "Bolivia, Plurinational State of",
    "Cape Verde": "Cabo Verde",
    "Congo, Republic of the...": "Congo",
    "Czech Republic": "Czechia",
    "Democratic People's Republic of Korea": "Korea, Democratic People's Republic of",
    "North Korea": "Korea, Democratic People's Republic of",
    "Democratic Republic of the Congo": "Congo, Democratic Republic of the",
    "Hong Kong (S.A.R.)": "Hong Kong",
    "Iran, Islamic Republic of...": "Iran, Islamic Republic of",
    "Libyan Arab Jamahiriya": "Libya",
    "Micronesia, Federated States of...": "Micronesia, Federated States of",
    "Moldova": "Moldova, Republic of",
    "Republic of Moldova": "Moldova, Republic of",
    "Netherlands": "Netherlands, Kingdom of the",
    "Palestine": "Palestine, State of",
    "Republic of Korea": "Korea, Republic of",
    "South Korea": "Korea, Republic of",
    "Republic of North Macedonia": "North Macedonia",
    "The former Yugoslav Republic of Macedonia": "North Macedonia",
    "Swaziland": "Eswatini",
    "Taiwan": "Taiwan, Province of China",
    "Turkey": "Türkiye",
    "United Republic of Tanzania": "Tanzania, United Republic of",
    "Venezuela, Bolivarian Republic of...": "Venezuela, Bolivarian Republic of",
}

# Regiones de la ONU traducidas
REGIONES = {"Africa": "África", "Asia": "Asia", "Europe": "Europa", "Oceania": "Oceanía",
            "Northern America": "América del Norte",
            "Latin America and the Caribbean": "América Latina y el Caribe"}


@functools.lru_cache(maxsize=1)
def tabla_regiones():
    """Tabla con el nombre, el código de 2 letras y la región de cada país."""
    iso = pd.read_csv(URL_PAISES_ISO, keep_default_na=False, na_values=[""])
    # La ONU pone a toda América junta: para América se usa la subregión,
    # que separa América del Norte de América Latina y el Caribe
    region = np.where(iso["region"] == "Americas", iso["sub-region"], iso["region"])
    iso["region_es"] = pd.Series(region).map(REGIONES)
    iso.loc[iso["alpha-2"] == "TW", "region_es"] = "Asia"     # la tabla ISO deja a Taiwán sin región
    # Kosovo no está en la norma ISO, pero aparece en los datos con el código XK
    kosovo = pd.DataFrame({"name": ["Kosovo"], "alpha-2": ["XK"], "region_es": ["Europa"]})
    return pd.concat([iso[["name", "alpha-2", "region_es"]], kosovo], ignore_index=True)

# Diccionarios de traducción: respuesta original (en inglés) → categoría en castellano.
# Cuando dos opciones de distintos años significan lo mismo, van a la misma categoría:
# así se "armonizan" los cuatro años.

ROL = {"I am a developer by profession": "Profesional",
       "I am not primarily a developer, but I write code sometimes as part of my work/studies": "Programa en su trabajo o estudio",
       "I am learning to code": "Aprendiendo",
       "I code primarily as a hobby": "Hobby",
       "I used to be a developer by profession, but no longer am": "Ex desarrollador",
       "I work with developers or my work supports developers but am not a developer by profession": "Trabaja con desarrolladores",
       "None of these": "Ninguna",
       # 2026 cambió la pregunta: ya no es "¿sos desarrollador?" sino "¿qué tanto programás en tu trabajo?"
       "I create code as a primary part of my job": "Profesional",
       "I create code occasionally": "Programa en su trabajo o estudio",
       "I review/maintain code but rarely create it": "Trabaja con desarrolladores",
       "I manage or support people who create code": "Trabaja con desarrolladores",
       "I do not create code": "Ninguna"}

EDAD = {"18-24 years old": "18-24", "25-34 years old": "25-34", "35-44 years old": "35-44",
        "45-54 years old": "45-54", "55-64 years old": "55-64", "65 years or older": "65+"}

EDUCACION = {"Primary/elementary school": "Primaria",
             "Secondary school (e.g. American high school, German Realschule or Gymnasium, etc.)": "Secundaria",
             "Some college/university study without earning a degree": "Universitario incompleto",
             "Associate degree (A.A., A.S., etc.)": "Tecnicatura",
             "Bachelor’s degree (B.A., B.S., B.Eng., etc.)": "Grado",
             "Bachelor's degree (B.A., B.S., B.Eng., etc.)": "Grado",          # 2026 usa otro apóstrofo
             "Master’s degree (M.A., M.S., M.Eng., MBA, etc.)": "Maestría",
             "Master's degree (M.A., M.S., M.Eng., MBA, etc.)": "Maestría",
             "Professional degree (JD, MD, Ph.D, Ed.D, etc.)": "Doctorado o profesional",
             "Something else": "Otro", "Other (please specify):": "Otro", "Other, please specify": "Otro"}

# 2025 y 2026 juntaron los tramos chicos en "menos de 20": se agrupan igual en los cuatro años
TAMANO_EMPRESA = {"Just me - I am a freelancer, sole proprietor, etc.": "Solo yo",
                  "2 to 9 employees": "Menos de 20", "10 to 19 employees": "Menos de 20",
                  "Less than 20 employees": "Menos de 20", "20 to 99 employees": "20 a 99",
                  "100 to 499 employees": "100 a 499", "500 to 999 employees": "500 a 999",
                  "1,000 to 4,999 employees": "1.000 a 4.999", "5,000 to 9,999 employees": "5.000 a 9.999",
                  "10,000 or more employees": "10.000 o más"}

SENTIMIENTO = {"Very unfavorable": "Muy desfavorable", "Unfavorable": "Desfavorable", "Indifferent": "Indiferente",
               "Unsure": "No sabe", "Favorable": "Favorable", "Very favorable": "Muy favorable",
               # 2026 usa "algo favorable / neutral" en lugar de "favorable / indiferente"
               "Somewhat favorable": "Favorable", "Neutral": "Indiferente",
               "Somewhat unfavorable": "Desfavorable", "Not sure": "No sabe"}

CONFIANZA = {"Highly distrust": "Desconfía mucho", "Somewhat distrust": "Desconfía algo",
             "Neither trust nor distrust": "Neutral", "Somewhat trust": "Confía algo", "Highly trust": "Confía mucho"}

# Pregunta de confianza de 2026 ("¿para qué tareas confiás en la IA?"): es otra pregunta,
# así que va en una columna aparte y no se mezcla con la confianza de 2023-2025
CONFIANZA_TAREAS = {"I trust it when I can easily verify the output": "Si puede verificarlo",
                    "I trust it for many tasks, but not important work decisions": "Muchas tareas, no decisiones importantes",
                    "I trust it for low-risk work tasks only": "Solo tareas de bajo riesgo",
                    "I do not trust it for most work tasks": "No confía para la mayoría",
                    "I trust it for many tasks, including important work decisions": "Incluso decisiones importantes",
                    "Not sure / I do not use AI tools": "No sabe"}

TAREAS_COMPLEJAS = {"Very poor at handling complex tasks": "Muy mal", "Bad at handling complex tasks": "Mal",
                    "Neither good or bad at handling complex tasks": "Ni bien ni mal",
                    "Good, but not great at handling complex tasks": "Bien, sin ser excelente",
                    "Very well at handling complex tasks": "Muy bien",
                    "I don't use AI tools for complex tasks / I don't know": "No la usa para eso"}

AMENAZA = {"Yes": "Sí", "No": "No", "I'm not sure": "No sabe"}

# 2025 usa otros cortes de frecuencia: se llevan a categorías que existen en todos los años
VISITAS_SO = {"Multiple times per day": "Varias veces al día", "Daily or almost daily": "Diaria",
              "A few times per week": "Varias veces por semana", "A few times per month or weekly": "Semanal o mensual",
              "Less than once per month or monthly": "Menos de una vez al mes",
              "Less than once every 2 - 3 months": "Menos de una vez al mes",
              "Infrequently, less than once per year": "Menos de una vez al mes"}

# Pregunta que solo existe en 2025 (en 2023, 2024 y 2026 queda vacía)
AGENTES = {"Yes, I use AI agents at work daily": "Sí, a diario", "Yes, I use AI agents at work weekly": "Sí, semanal",
           "Yes, I use AI agents at work monthly or infrequently": "Sí, mensual o menos",
           "No, I use AI exclusively in copilot/autocomplete mode": "No, solo autocompletado",
           "No, but I plan to": "No, pero planea", "No, and I don't plan to": "No y no planea"}

# El puesto (DevType) tiene más de 30 valores: se agrupan en familias para que cada grupo
# tenga suficientes personas. Los puestos "Developer, ..." van a "Desarrollo" (ver familia_de_rol).
FAMILIA_ROL = {
    "Datos e IA": ["AI/ML engineer", "Applied scientist", "Data engineer", "Engineer, data", "Data or business analyst",
                   "Data scientist", "Data scientist or machine learning specialist", "Developer, AI",
                   "Developer, AI apps or physical AI", "Research & Development role", "Scientist", "Academic researcher"],
    "Infraestructura y seguridad": ["Cloud infrastructure engineer", "DevOps specialist", "DevOps engineer or professional",
                                    "Engineer, site reliability", "System administrator", "Database administrator",
                                    "Database administrator or engineer", "Security professional",
                                    "Cybersecurity or InfoSec professional", "Support engineer or analyst"],
    "Gestión": ["Engineering manager", "Product manager", "Project manager", "Senior Executive (C-Suite, VP, etc.)",
                "Senior executive (C-suite, VP, etc.)", "Founder, technology or otherwise"],
    "Estudiante": ["Student"],
}
ROL_A_FAMILIA = {rol: familia for familia, roles in FAMILIA_ROL.items() for rol in roles}


# Funciones para las preguntas que no se pueden traducir opción por opción con un diccionario

def familia_de_rol(rol):
    if pd.isna(rol):
        return np.nan
    if rol in ROL_A_FAMILIA:
        return ROL_A_FAMILIA[rol]
    if rol.startswith("Developer") or rol == "Architect, software or solutions":
        return "Desarrollo"
    return "Otro"


def uso_ia(respuesta):
    """Lleva las opciones de los cuatro años a Usa / Planea usar / No usa.
    En 2025 "Yes, daily", "Yes, weekly"... empiezan todas con "Yes", así que caen en Usa.
    En 2026 la pregunta es "¿qué herramientas de IA usás?": "I don't use AI tools" es No usa
    y cualquier lista de herramientas es Usa. En 2026 no existe la opción "planeo usar"."""
    if pd.isna(respuesta):
        return np.nan
    if respuesta.startswith("Yes"):
        return "Usa"
    if respuesta.startswith("No, but"):
        return "Planea usar"
    if respuesta.startswith(("No", "I don")):
        return "No usa"
    return "Usa"


def frecuencia_ia(respuesta):
    """Solo 2025 pregunta con qué frecuencia; en 2023, 2024 y 2026 queda vacía."""
    frecuencias = {"Yes, I use AI tools daily": "Diaria", "Yes, I use AI tools weekly": "Semanal",
                   "Yes, I use AI tools monthly or infrequently": "Mensual o menos"}
    return frecuencias.get(respuesta, np.nan)


def situacion_laboral(respuesta):
    """En 2023-2024 se podían marcar varias opciones: se toma la principal."""
    if pd.isna(respuesta):
        return np.nan
    for clave, valor in [("Employed", "Empleado"), ("Independent", "Independiente"), ("Student", "Estudiante"),
                         ("Not employed", "Sin empleo"), ("Retired", "Jubilado")]:
        if clave in respuesta:
            return valor
    return np.nan


def trabajo_remoto(respuesta):
    """Lo que no es 100 % remoto ni 100 % presencial es híbrido (2025 tiene varias opciones híbridas)."""
    if pd.isna(respuesta):
        return np.nan
    if respuesta == "Remote":
        return "Remoto"
    if respuesta == "In-person":
        return "Presencial"
    return "Híbrido"


def aprendio_ia(respuesta):
    """LearnCodeAI: si en el último año aprendió a usar herramientas de IA, y por qué motivo."""
    if pd.isna(respuesta):
        return np.nan
    if "for my job" in respuesta and respuesta.startswith("Yes"):
        return "Sí, por trabajo"
    if respuesta.startswith("Yes"):
        return "Sí, por curiosidad"
    return "No"

def curar_encuestas(ruta_raw, regiones):
    # La pregunta de confianza cambia de nombre según el año (punto 2 de la lista de arriba).
    # En 2026 es otra pregunta, con otras opciones: no se puede comparar y queda vacía.
    columna_confianza = {2023: "AIBen", 2024: "AIAcc", 2025: "AIAcc"}

    # En 2026 varias columnas cambiaron de nombre: se les pone el nombre de los años anteriores
    renombres_2026 = {"CodeMain": "MainBranch", "Role": "DevType", "Education": "EdLevel",
                      "WorkSetting": "RemoteWork", "AISentiment": "AISent",
                      "LanguagesHaveWorkedWith": "LanguageHaveWorkedWith"}
    # Cada año se procesa por separado y al final se apilan las cuatro tablas
    partes = []
    for anio in (2023, 2024, 2025, 2026):
        crudo = pd.read_csv(f"{ruta_raw}/stackoverflow_survey/results_{anio}.csv", low_memory=False)
        crudo = crudo.rename(columns=renombres_2026)
        crudo = crudo[crudo["Age"] != "Under 18 years old"]      # fuera los menores de 18

        # Si ese año no tiene la pregunta, la columna queda vacía
        def columna(nombre):
            return crudo[nombre] if nombre in crudo else pd.Series(np.nan, index=crudo.index)

        # Experiencia profesional: WorkExp y, si falta, YearsCodePro
        experiencia = anios_a_numero(columna("WorkExp"))
        if "YearsCodePro" in crudo:
            experiencia = experiencia.fillna(anios_a_numero(crudo["YearsCodePro"]))

        # Salarios fuera del rango 1.000–1.000.000 USD quedan vacíos (la persona se conserva)
        salario = crudo["ConvertedCompYearly"]
        salario = salario.where(salario.between(1_000, 1_000_000))

        # Los lenguajes vienen en un solo texto separado por ";" (ej.: "Python;SQL;Bash")
        lenguajes = columna("LanguageHaveWorkedWith").astype("string")

        # Tabla del año: columnas con nombre nuevo y respuestas traducidas
        parte = pd.DataFrame({
            "id_respuesta": str(anio) + "_" + crudo["ResponseId"].astype(str),
            "anio": anio,
            "rol_principal": crudo["MainBranch"].map(ROL),
            "edad": crudo["Age"].map(EDAD),
            "experiencia_profesional": experiencia,
            "tipo_desarrollador": crudo["DevType"],
            "familia_rol": crudo["DevType"].map(familia_de_rol),
            "pais": crudo["Country"],
            "salario_anual_usd": salario,
            "nivel_educativo": crudo["EdLevel"].map(EDUCACION),
            "tamano_empresa": crudo["OrgSize"].map(TAMANO_EMPRESA),
            "situacion_laboral": crudo["Employment"].map(situacion_laboral),
            "trabajo_remoto": crudo["RemoteWork"].map(trabajo_remoto),
            "uso_ia": crudo["AISelect"].map(uso_ia),
            "frecuencia_ia": crudo["AISelect"].map(frecuencia_ia),
            "sentimiento_ia": crudo["AISent"].map(SENTIMIENTO),
            "confianza_ia": columna(columna_confianza.get(anio, "")).map(CONFIANZA),
            "confianza_tareas_ia": columna("AITrust").map(CONFIANZA_TAREAS),
            "ia_tareas_complejas": columna("AIComplex").map(TAREAS_COMPLEJAS),
            "amenaza_ia": columna("AIThreat").map(AMENAZA),
            "satisfaccion_laboral": pd.to_numeric(columna("JobSat"), errors="coerce"),
            "visitas_stackoverflow": columna("SOVisitFreq").map(VISITAS_SO),
            "usa_agentes_ia": columna("AIAgents").map(AGENTES),
            "aprendio_herramientas_ia": columna("LearnCodeAI").map(aprendio_ia),
            "cant_lenguajes": lenguajes.str.count(";") + 1,
            "usa_python": lenguajes.str.contains("Python", regex=False),
            "usa_javascript": lenguajes.str.contains("JavaScript", regex=False),
            "usa_typescript": lenguajes.str.contains("TypeScript", regex=False),
        })
        partes.append(parte)

    # Columnas que se calculan sobre la tabla ya unida
    encuestas = pd.concat(partes, ignore_index=True)
    encuestas["es_profesional"] = encuestas["rol_principal"].eq("Profesional")
    # Experiencia en tramos (0-2, 3-5...) para comparar grupos en los gráficos
    encuestas["tramo_experiencia"] = pd.cut(encuestas["experiencia_profesional"], [-1, 2, 5, 10, 20, 100],
                                            labels=["0-2", "3-5", "6-10", "11-20", "21+"]).astype("string")
    # Región: primero se corrige el nombre del país y después se busca en la tabla ISO
    nombre_corregido = encuestas["pais"].replace(CORRECCION_PAISES)
    encuestas["region"] = nombre_corregido.map(regiones.set_index("name")["region_es"])
    return encuestas

AGENTES_IA = {"OpenAI_Codex": "Codex", "Copilot": "Copilot", "Cursor": "Cursor", "Devin": "Devin",
              "Claude_Code": "Claude Code", "Google_Jules": "Jules"}
CARPETA_AIDEV = "aidev_v5"   # versión 5 de AIDev (PRs hasta el 31 de marzo de 2026)


def curar_aidev_mensual(ruta_raw):
    import duckdb
    # all_pull_request pesa 6,7 GB: no entra en la memoria de una compu común.
    # DuckDB lo recorre por partes desde el disco y devuelve solo el resumen:
    # una fila por mes y agente con los PRs abiertos, cerrados y aceptados.
    mensual = duckdb.sql(f"""
        SELECT date_trunc('month', strptime(created_at, '%Y-%m-%dT%H:%M:%SZ')) AS mes,
               agent,
               count(*) AS prs,
               sum(CASE WHEN state = 'closed' THEN 1 ELSE 0 END) AS cerrados,
               sum(CASE WHEN merged_at IS NOT NULL THEN 1 ELSE 0 END) AS aceptados,
               min(strptime(created_at, '%Y-%m-%dT%H:%M:%SZ')) AS primer_pr,
               max(strptime(created_at, '%Y-%m-%dT%H:%M:%SZ')) AS ultimo_pr
        FROM '{ruta_raw}/{CARPETA_AIDEV}/all_pull_request.parquet'
        GROUP BY mes, agent
        ORDER BY mes, agent""").df()
    mensual["agente"] = mensual["agent"].map(AGENTES_IA)

    # Días del mes que cubren los datos (el primer y el último mes están incompletos):
    # desde el inicio del mes (o el primer dato) hasta el fin del mes (o el último dato)
    inicio, fin = mensual["primer_pr"].min().normalize(), mensual["ultimo_pr"].max().normalize()
    fin_de_mes = mensual["mes"] + pd.offsets.MonthEnd(0)
    desde = mensual["mes"].where(mensual["mes"] > inicio, inicio)
    hasta = fin_de_mes.where(fin_de_mes < fin, fin)
    mensual["dias_con_datos"] = (hasta - desde).dt.days + 1
    mensual["prs_por_dia"] = (mensual["prs"] / mensual["dias_con_datos"]).round(1)
    # % de aceptados sobre los cerrados: los abiertos todavía no tienen respuesta
    mensual["pct_aceptados"] = (100 * mensual["aceptados"] / mensual["cerrados"]).round(1)
    return mensual[["mes", "agente", "prs", "dias_con_datos", "prs_por_dia", "pct_aceptados"]]


# Prefijo "convencional" al inicio del título, ej.: "feat: ...", "[fix] ..."
PATRON_TIPO = r"^\s*\[?(feat|fix|docs|refactor|chore|test|build|ci|perf|style)\b"
# Si no hay prefijo: primer verbo del título → tipo de tarea (se revisa en este orden)
VERBOS_TIPO = [("feat", ("add", "implement", "create", "introduce", "support", "enable", "new")),
               ("fix", ("fix", "resolve", "correct", "handle", "prevent", "bug")),
               ("refactor", ("refactor", "improve", "update", "optimize", "clean", "simplify", "rename", "migrate")),
               ("docs", ("doc", "readme")),
               ("test", ("test",)),
               ("chore", ("remove", "delete", "bump", "upgrade", "chore"))]


def tipo_de_tarea(titulo):
    """Primero busca el prefijo convencional (feat:, fix:...); si no está, el primer verbo del título."""
    titulo = str(titulo).lower()
    convencional = re.match(PATRON_TIPO, titulo)
    if convencional:
        return convencional.group(1)
    # Primera palabra del título, sin números ni signos
    primera = re.sub(r"[^a-z]", " ", titulo).split()
    primera = primera[0] if primera else ""
    for tipo, verbos in VERBOS_TIPO:
        if primera.startswith(verbos):
            return tipo
    return "otro"


# Menciona un issue: "#123" o palabras como fixes / closes / resolved
PATRON_ISSUE = r"(?i)#\d+|\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?)\b"


def curar_aidev_prs(ruta_raw):
    import duckdb
    carpeta = f"{ruta_raw}/{CARPETA_AIDEV}"

    # PRs de repos con más de 100 estrellas; solo los cerrados (ya tienen respuesta: aceptado o no).
    # Las descripciones son textos largos: DuckDB calcula su largo y si mencionan un issue
    # sin traer el texto completo a memoria.
    prs = duckdb.sql(f"""
        SELECT id, repo_id, agent, title, created_at, closed_at, merged_at,
               length(coalesce(body, '')) AS largo_descripcion,
               regexp_matches(coalesce(body, ''), '{PATRON_ISSUE}') AS menciona_issue
        FROM '{carpeta}/pull_request.parquet'
        WHERE state = 'closed'""").df()

    # Archivos de cada PR (12 GB): tamaño del cambio y qué tipo de archivos toca, resumido por PR.
    # Un archivo es de test si su ruta dice "test", y de documentación si es .md, .rst o .txt.
    por_pr = duckdb.sql(f"""
        SELECT pr_id,
               count(DISTINCT sha) AS commits,
               count(DISTINCT filename) AS archivos,
               coalesce(sum(additions), 0) AS lineas_agregadas,
               coalesce(sum(deletions), 0) AS lineas_borradas,
               avg(CASE WHEN contains(lower(filename), 'test') THEN 1 ELSE 0 END) AS pct_archivos_test,
               avg(CASE WHEN suffix(lower(filename), '.md') OR suffix(lower(filename), '.rst')
                             OR suffix(lower(filename), '.txt') THEN 1 ELSE 0 END) AS pct_archivos_docs
        FROM '{carpeta}/pr_commit_details.parquet'
        GROUP BY pr_id""").df().set_index("pr_id")

    # Revisiones (solo para describir: ocurren después de abrir el PR).
    # Por PR: si alguna revisión aprobó, si alguna pidió cambios y si revisó un bot.
    revisiones = pd.read_parquet(f"{carpeta}/pr_reviews.parquet", columns=["pr_id", "state", "user_type"])
    rev = revisiones.assign(aprobado=revisiones["state"].eq("APPROVED"),
                            cambios=revisiones["state"].eq("CHANGES_REQUESTED"),
                            bot=revisiones["user_type"].eq("Bot"))
    rev = rev.groupby("pr_id").agg(aprobado_en_revision=("aprobado", "any"),
                                   pidieron_cambios=("cambios", "any"), reviso_bot=("bot", "any"))

    repos = pd.read_parquet(f"{carpeta}/repository.parquet", columns=["id", "language", "stars"])
    # Lenguaje del repo: quedan los 12 más comunes y el resto va a "Otro"
    # (si no, habría cientos de categorías con muy pocos PRs)
    principales = repos["language"].value_counts().index[:12]
    repos["lenguaje_repo"] = repos["language"].where(repos["language"].isin(principales), "Otro")
    repos["lenguaje_repo"] = repos["lenguaje_repo"].where(repos["language"].notna(), "Sin dato")

    # Tabla base: una fila por PR con lo que se sabe al abrirlo, más la respuesta (aceptado) y la duración
    creado = pd.to_datetime(prs["created_at"], utc=True)
    cerrado = pd.to_datetime(prs["closed_at"], utc=True)
    tabla = pd.DataFrame({
        "pr_id": prs["id"],
        "repo_id": prs["repo_id"],
        "agente": prs["agent"].map(AGENTES_IA),
        "fecha_creacion": creado.dt.tz_localize(None),
        "mes": creado.dt.tz_localize(None).dt.to_period("M").dt.to_timestamp(),
        "aceptado": prs["merged_at"].notna(),
        "tipo_tarea": prs["title"].map(tipo_de_tarea),
        "largo_descripcion": prs["largo_descripcion"],
        "menciona_issue": prs["menciona_issue"],
        "horas_hasta_cierre": ((cerrado - creado).dt.total_seconds() / 3600).round(2),
    })
    # Se le pegan los datos de archivos, del repositorio y de las revisiones.
    # Se conservan todos los PRs aunque les falte alguno de esos datos.
    tabla = (tabla.merge(por_pr, left_on="pr_id", right_index=True, how="left")
                  .merge(repos[["id", "lenguaje_repo", "stars"]].rename(columns={"stars": "estrellas_repo"}),
                         left_on="repo_id", right_on="id", how="left").drop(columns="id")
                  .merge(rev, left_on="pr_id", right_index=True, how="left"))
    tabla["tuvo_revision"] = tabla["pr_id"].isin(revisiones["pr_id"])
    # Los PRs sin revisiones quedan vacíos en estas columnas: se pasan a False
    for col in ["aprobado_en_revision", "pidieron_cambios", "reviso_bot"]:
        tabla[col] = tabla[col].eq(True)
    # Algunos PRs no tienen el detalle de archivos en AIDev: se marcan para poder filtrarlos
    tabla["sin_detalle"] = tabla["archivos"].fillna(0).eq(0)
    for col in ["pct_archivos_test", "pct_archivos_docs"]:
        tabla[col] = tabla[col].round(3)

    # Orden final de las columnas
    orden = ["pr_id", "repo_id", "agente", "fecha_creacion", "mes", "aceptado", "tipo_tarea", "largo_descripcion",
             "menciona_issue", "commits", "archivos", "lineas_agregadas", "lineas_borradas", "pct_archivos_test",
             "pct_archivos_docs", "sin_detalle", "lenguaje_repo", "estrellas_repo", "tuvo_revision",
             "aprobado_en_revision", "pidieron_cambios", "reviso_bot", "horas_hasta_cierre"]
    return tabla[orden]

def curar_aigcodeset(ruta_raw):
    ruta = f"{ruta_raw}/aigcodeset/all_data_with_ada_embeddings_will_be_splitted_into_train_test_set.csv"
    # Solo las columnas útiles: no se leen los embeddings (son casi todo el peso del archivo)
    codigo = pd.read_csv(ruta, usecols=["problem_id", "LLM", "code", "label", "code_lines",
                                           "blank_lines", "comments", "functions"])
    codigo = codigo.drop_duplicates(subset="code").reset_index(drop=True)   # fuera los programas repetidos
    modelos = {"Human": "Humano", "GEMINI": "Gemini", "LLAMA": "Llama", "CODESTRAL": "Codestral"}
    # Tabla final con nombres en castellano; es_ia es lo que se va a predecir
    return pd.DataFrame({
        "problema": codigo["problem_id"],
        "es_ia": codigo["label"].astype(bool),
        "modelo": codigo["LLM"].map(modelos),
        "codigo": codigo["code"],
        "lineas_codigo": codigo["code_lines"],
        "lineas_blanco": codigo["blank_lines"],
        "comentarios": codigo["comments"],
        "funciones": codigo["functions"],
    })

PAISES_INDEED = ["US", "GB", "CA", "AU", "DE", "FR"]


def curar_indeed_sectores(ruta_raw):
    partes = []
    for pais in PAISES_INDEED:
        crudo = pd.read_csv(f"{ruta_raw}/indeed/job_postings_by_sector_{pais}.csv", parse_dates=["date"])
        crudo = crudo[crudo["variable"] == "total postings"]   # los avisos "nuevos" dan la misma curva
        # Se descartan los meses con menos de 28 días de datos (el último está incompleto)
        dias = crudo.groupby(crudo["date"].dt.to_period("M"))["date"].nunique()
        meses_completos = dias[dias >= 28].index
        crudo = crudo[crudo["date"].dt.to_period("M").isin(meses_completos)]
        # Promedio mensual del índice de avisos de cada sector
        mensual = (crudo.groupby([crudo["date"].dt.to_period("M").dt.to_timestamp(), "display_name"])
                        ["indeed_job_postings_index"].mean().round(2).reset_index())
        mensual.columns = ["mes", "sector", "indice_avisos"]
        mensual.insert(0, "pais", pais)
        partes.append(mensual)
    sectores = pd.concat(partes, ignore_index=True)
    # Marca el sector de software: es el que se compara contra el resto
    sectores["es_software"] = sectores["sector"].eq("Software Development")
    return sectores



def curar_github(ruta_raw, regiones):
    # Se leen las cuentas (developers) y los pushes, y se unen por país y trimestre
    tablas = []
    for fuente, nombre in [("developers", "cuentas"), ("git_pushes", "pushes")]:
        crudo = pd.read_csv(f"{ruta_raw}/innovation_graph/{fuente}.csv", keep_default_na=False, na_values=[""])
        tablas.append(crudo.rename(columns={fuente: nombre, "iso2_code": "pais_iso2", "year": "anio",
                                            "quarter": "trimestre"}))
    github = tablas[0].merge(tablas[1], on=["pais_iso2", "anio", "trimestre"], how="outer")
    github = github[github["pais_iso2"] != "EU"]   # EU es la suma de los países europeos: se contaría dos veces
    github["region"] = github["pais_iso2"].map(regiones.set_index("alpha-2")["region_es"])
    return github.sort_values(["pais_iso2", "anio", "trimestre"]).reset_index(drop=True)


def curar_preguntas_so(ruta_raw):
    crudo = pd.read_csv(f"{ruta_raw}/otros/so_preguntas_mensuales_SEDE.csv")
    # La consulta trae año y mes en columnas separadas: se arma una fecha (día 1 del mes)
    preguntas = pd.DataFrame({"mes": pd.to_datetime(dict(year=crudo["Anio"], month=crudo["Mes"], day=1)),
                              "preguntas": crudo["Preguntas"]}).sort_values("mes")
    return preguntas.iloc[:-1].reset_index(drop=True)   # el último mes está incompleto


def curar_fred(ruta_raw):
    crudo = pd.read_csv(f"{ruta_raw}/otros/fred_CES6054150001.csv", parse_dates=["observation_date"])
    crudo.columns = ["mes", "empleos_miles"]
    return crudo[crudo["mes"] >= "2018-01-01"].reset_index(drop=True)


def curar_epoch(ruta_raw):
    swe = pd.read_csv(f"{ruta_raw}/otros/epoch/swe_bench_verified.csv")
    metr = pd.read_csv(f"{ruta_raw}/otros/epoch/metr_time_horizons_external.csv")
    # Los dos benchmarks tienen columnas distintas: se llevan al mismo formato y se apilan
    swe = pd.DataFrame({"modelo": swe["Model version"], "organizacion": swe["Organization"],
                        "fecha_lanzamiento": swe["Release date"], "benchmark": "SWE-bench Verified (% resuelto)",
                        "valor": (100 * swe["mean_score"]).round(1)})
    metr = pd.DataFrame({"modelo": metr["Model version"], "organizacion": metr["Organization"],
                         "fecha_lanzamiento": metr["Release date"], "benchmark": "METR (minutos de tarea)",
                         "valor": metr["Time horizon"].round(1)})
    epoch = pd.concat([swe, metr], ignore_index=True)
    epoch["fecha_lanzamiento"] = pd.to_datetime(epoch["fecha_lanzamiento"], errors="coerce")
    # Sin fecha o sin resultado no sirven para la serie de tiempo
    return epoch.dropna(subset=["fecha_lanzamiento", "valor"]).sort_values("fecha_lanzamiento").reset_index(drop=True)

def curar_cessi_empleo():
    # Puestos registrados en empresas de software (promedio anual), reporte CESSI/OPSSI oct-2026
    anuales = {2015: 97_200, 2016: 100_320, 2017: 104_724, 2018: 109_364, 2019: 116_900, 2020: 122_687,
               2021: 134_129, 2022: 146_975, 2023: 151_545, 2024: 157_859, 2025: 162_598}
    tabla = pd.DataFrame({"periodo": [str(a) for a in anuales], "tipo": "promedio anual",
                          "puestos": list(anuales.values())})
    # Dos trimestres comparables: el 2.º de 2026 (dato del reporte) y el 4.º de 2025,
    # que sale de sumarle la baja informada del primer semestre (549 puestos)
    segundo_2026 = 162_708
    baja_semestre = 549
    trimestres = pd.DataFrame({"periodo": ["2025-T4", "2026-T2"], "tipo": ["trimestre (calculado)", "trimestre"],
                               "puestos": [segundo_2026 + baja_semestre, segundo_2026]})
    return pd.concat([tabla, trimestres], ignore_index=True)


def curar_cessi_expectativas():
    # % de empresas según lo que planean con su personal (los redondeos pueden no sumar 100)
    return pd.DataFrame({"relevamiento": ["2026-02", "2026-02", "2026-02", "2026-08", "2026-08", "2026-08"],
                         "plan": ["Reducirlo", "Mantenerlo", "Aumentarlo"] * 2,
                         "pct_empresas": [7, 42, 52, 33, 28, 40]})


def curar_cessi_exportaciones():
    # Exportaciones de software de los últimos 12 meses, en millones de dólares
    return pd.DataFrame({"periodo": ["12 meses a oct-2026"], "exportaciones_musd": [2_967]})


def curar_bls():
    # Desarrolladores de software ocupados en EE.UU., en miles (CPS, tabla 11b, promedio anual)
    return pd.DataFrame({"anio": [2022, 2023, 2024, 2025], "ocupados_miles": [2_085, 2_134, np.nan, 2_254],
                         "nota": ["", "", "no se pudo descargar", ""]})


# Cada fuente con las tablas que genera y la función que las arma
FUENTES = {
    "encuestas": {"so_encuestas_2023_2026": lambda ruta: curar_encuestas(ruta, tabla_regiones())},
    "aidev": {"aidev_mensual": curar_aidev_mensual, "aidev_prs": curar_aidev_prs},
    "aigcodeset": {"aigcodeset": curar_aigcodeset},
    "indeed": {"indeed_sectores_mensual": curar_indeed_sectores},
    "github": {"github_paises_trimestral": lambda ruta: curar_github(ruta, tabla_regiones())},
    "preguntas_so": {"so_preguntas_mensuales": curar_preguntas_so},
    "fred": {"fred_empleo_software": curar_fred},
    "epoch": {"epoch_capacidad_ia": curar_epoch},
}

# Tablas cargadas a mano: no dependen de ningún archivo crudo
MANUALES = {"cessi_empleo": curar_cessi_empleo, "cessi_expectativas": curar_cessi_expectativas,
            "cessi_exportaciones": curar_cessi_exportaciones, "bls_desarrolladores": curar_bls}
