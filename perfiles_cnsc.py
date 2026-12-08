# perfiles_cnsc.py
# Perfiles, ejes temáticos y constructores psicométricos (CNSC / ICFES / MEN Colombia)

import random
PERFILES_CONCURSO_DOCENTE = {
    "Matemáticas (Análisis Gráfico y Resolución de Problemas)": {
        "normativa": "Resolución MEN 003842 de 2022, DBA V.2 (6.° a 11.°) y Diseño Centrado en Evidencias (DCE) ICFES/CNSC.",
        "ejes": [
            "Pensamiento Aleatorio y Sistemas de Datos (Estadística y Probabilidad)",
            "Pensamiento Variacional y Sistemas Algebraicos y Analíticos (Álgebra y Cálculo)",
            "Pensamiento Espacial y Sistemas Geométricos (Geometría y Trigonometría)",
        ],
        "requiere_grafica": True,
    },
    "Lectura Crítica y Competencias Comunicativas": {
        "normativa": "Marco de Referencia ICFES / CNSC - Lectura Crítica y Resolución MEN 003842 de 2022.",
        "ejes": [
            "Identificación y articulación de contenidos locales del texto",
            "Comprensión global y sentido del texto",
            "Reflexión crítica y evaluación de validez de argumentos",
        ],
        "requiere_grafica": False,
    },
    "Razonamiento Cuantitativo (Transversal Todas las Áreas)": {
        "normativa": "Marco de Referencia ICFES / CNSC - Razonamiento Cuantitativo.",
        "ejes": [
            "Interpretación y representación de datos",
            "Formulación y ejecución de estrategias cuantitativas",
            "Argumentación y validación de procedimientos",
        ],
        "requiere_grafica": True,
    },
    "Pedagogía, Currículo y Evaluación (Decreto 1278 / 1290)": {
        "normativa": "Ley 115 de 1994, Decreto 1278 de 2002, Decreto 1290 de 2009 y Resolución MEN 003842 de 2022.",
        "ejes": [
            "Diseño curricular, PEI, planeación de aula y DBA",
            "Evaluación formativa, sumativa y criterios de promoción (Decreto 1290)",
            "Inclusión educativa (Decreto 1421 de 2017 - PIAR y DUA) y convivencia escolar (Ley 1620)",
        ],
        "requiere_grafica": False,
    },
    "Competencias Comportamentales y Liderazgo Docente": {
        "normativa": "Anexo Técnico CNSC - Competencias Comportamentales Docentes y Directivos Docentes.",
        "ejes": [
            "Liderazgo pedagógico y trabajo en equipo",
            "Comunicación asertiva y resolución pacífica de conflictos",
            "Compromiso social e institucional y orientación al logro",
        ],
        "requiere_grafica": False,
    },
}


PROMPT_MATEMATICAS_GRAFICO_CNSC = """
Actúa como constructor experto de ítems psicométricos del ICFES y la CNSC (Concurso Docente Colombia),
bajo el Diseño Centrado en Evidencias (DCE), los Derechos Básicos de Aprendizaje (DBA V.2 de 6.° a 11.°)
y la Resolución MEN 003842 de 2022.

Genera UNA situación problema de Matemáticas o Razonamiento Cuantitativo (Estadística, Probabilidad,
Trigonometría o Álgebra) que exija obligatoriamente ANÁLISIS GRÁFICO.
REGLA DE NO REDUNDANCIA: Los datos numéricos clave necesarios para responder DEBEN aparecer únicamente
en la especificación de la gráfica (ejes, barras, porcentajes, puntos clave o vértices), sin repetirlos
en el texto del enunciado, obligando al aspirante a leer la gráfica.

Responde ÚNICAMENTE con un objeto JSON válido con esta estructura exacta (sin markdown ni texto fuera del JSON):
{
  "area": "Matemáticas",
  "eje_tematico": "Pensamiento Aleatorio | Pensamiento Variacional | Pensamiento Espacial y Métrico",
  "fuente_normativa": "DBA V.2 / Resolución MEN 003842 de 2022 / Marco ICFES-CNSC",
  "grafica": {
    "tipo": "barras | torta | boxplot | funcion | geometria | linea",
    "titulo": "Título descriptivo de la gráfica",
    "eje_x": "Nombre de la variable independiente con unidades",
    "eje_y": "Nombre de la variable dependiente con unidades",
    "categorias": ["Cat 1", "Cat 2", "Cat 3", "Cat 4"],
    "valores":,
    "expresion": "2*x**2 - 4*x + 1",
    "x_min": -2,
    "x_max": 4,
    "puntos_clave": [[1, -1, "Vértice (1,-1)"], [0, 1, "Corte Y (0,1)"]],
    "vertices": [[0, 0, "A(0,0)"], [4, 0, "B(4,0)"], [0, 3, "C(0,3)"]],
    "grupos": {"Grupo A":, "Grupo B": [8, 14, 16, 19, 25]},
    "x_valores":,
    "y_valores": [5, 9, 14, 20]
  },
  "niveles": [
    {
      "nivel": 1,
      "dificultad": "Fácil (Lectura directa e interpretación básica)",
      "competencia": "Interpretación y Representación",
      "enunciado": "Pregunta inicial motivadora de lectura directa sobre la gráfica...",
      "opciones": {"A": "...", "B": "...", "C": "...", "D": "..."},
      "correcta": "A",
      "justificacion": "Explicación paso a paso citando el estándar MEN/CNSC y por qué los distractores representan errores típicos de lectura gráfica."
    },
    {
      "nivel": 2,
      "dificultad": "Difícil (Cálculo intermedio y relación entre variables)",
      "competencia": "Formulación y Ejecución",
      "enunciado": "Sobre la misma gráfica, pregunta de mayor exigencia operativa...",
      "opciones": {"A": "...", "B": "...", "C": "...", "D": "..."},
      "correcta": "B",
      "justificacion": "Explicación detallada del procedimiento y análisis de distractores."
    },
    {
      "nivel": 3,
      "dificultad": "Complejo (Modelación, predicción o argumentación tipo CNSC)",
      "competencia": "Argumentación / Formulación Avanzada",
      "enunciado": "Sobre la misma gráfica, situación compleja de modelación o validación de afirmaciones...",
      "opciones": {"A": "...", "B": "...", "C": "...", "D": "..."},
      "correcta": "C",
      "justificacion": "Explicación detallada y sustento psicométrico CNSC."
    }
  ]
}
INSTRUCCIÓN TÉCNICA: Llena únicamente los campos de 'grafica' que correspondan al 'tipo' seleccionado:
- Si tipo == 'barras' o 'torta': usa 'categorias' y 'valores'.
- Si tipo == 'boxplot': usa 'grupos'.
- Si tipo == 'funcion': usa 'expresion' (sintaxis Python/NumPy válida), 'x_min', 'x_max' y 'puntos_clave'.
- Si tipo == 'geometria': usa 'vertices'.
- Si tipo == 'linea': usa 'x_valores' y 'y_valores'.
"""


PROMPT_GENERAL_CNSC = """
Actúa como constructor experto de ítems psicométricos de la CNSC y el ICFES para el Concurso Docente en Colombia,
bajo el Diseño Centrado en Evidencias (DCE) y la normativa vigente del Ministerio de Educación Nacional (MEN).

Genera UNA situación pedagógica o disciplinar realista del contexto escolar colombiano para el área indicada,
con 4 opciones de respuesta (A, B, C, D) donde solo una es la clave correcta y las otras 3 son distractores plausibles.

Responde ÚNICAMENTE con un objeto JSON válido con esta estructura exacta (sin markdown ni texto fuera del JSON):
{
  "area": "{area}",
  "eje_tematico": "{eje}",
  "fuente_normativa": "{normativa}",
  "grafica": null,
  "niveles": [
    {
      "nivel": 1,
      "dificultad": "Estándar CNSC (Juicio Situacional / Disciplinar)",
      "competencia": "Competencia evaluada según Resolución MEN 003842 de 2022",
      "enunciado": "Caso situacional escolar completo y pregunta...",
      "opciones": {"A": "...", "B": "...", "C": "...", "D": "..."},
      "correcta": "A",
      "justificacion": "Fundamento normativo y pedagógico detallado de la respuesta correcta y análisis de por qué las demás opciones no proceden."
    }
  ]
}
"""
def obtener_prompt_cnsc(area: str, eje: str = "") -> str:
    """Devuelve el prompt estructurado adecuado según si el área requiere análisis gráfico."""
    perfil = PERFILES_CONCURSO_DOCENTE.get(area, {})
    if perfil.get("requiere_grafica", False):
            eje_graf = eje or (perfil.get("ejes", ["General"])[0])
            eje_lower = eje_graf.lower()
            if "espacial" in eje_lower or "geom" in eje_lower or "métrico" in eje_lower:
                tipo_forzado = "poligono (plano cartesiano con vértices cerrados)"
                instruccion_tipo = 'Usa OBLIGATORIAMENTE "tipo": "poligono" y "vertices": {"A": [x1, y1], "B": [x2, y2], ...}. PROHIBIDO usar barras.'
            elif "variacional" in eje_lower or "algebra" in eje_lower or "func" in eje_lower:
                tipo_forzado = random.choice(["lineas (función o tendencia continua)", "dispersion (nube de puntos)"])
                instruccion_tipo = f'Usa OBLIGATORIAMENTE "tipo": "{tipo_forzado.split()[0]}" con "categorias" y "valores" (o "series"). PROHIBIDO usar barras.'
            else:
                tipo_forzado = random.choice(["torta (distribución porcentual circular)", "lineas (serie temporal)", "dispersion (correlación de variables)"])
                instruccion_tipo = f'Usa OBLIGATORIAMENTE "tipo": "{tipo_forzado.split()[0]}". PROHIBIDO usar diagramas de barras en esta pregunta.'
            return (
                PROMPT_MATEMATICAS_GRAFICO_CNSC
                + f"\nEnfoca especialmente esta pregunta en el eje: {eje_graf}."
                + f"\nREPRESENTACIÓN VISUAL OBLIGATORIA: Debes construir el problema alrededor de un diagrama de tipo {tipo_forzado}. {instruccion_tipo}"
                + "\nREGLA MATEMÁTICA ESTRICTA: Usa únicamente números exactos o ternas pitagóricas enteras (3-4-5, 6-8-10, 5-12-13). Verifica desigualdades estrictas (> vs >=) antes de fijar la clave correcta y nunca escribas dudas ni autocorrecciones en la justificación."
            )


    eje_final = eje or (perfil.get("ejes", ["General"])[0])
    normativa_final = perfil.get("normativa", "Normativa MEN / CNSC vigente")
    return (
        PROMPT_GENERAL_CNSC
        .replace("{area}", str(area))
        .replace("{eje}", str(eje_final))
        .replace("{normativa}", str(normativa_final))
    )
