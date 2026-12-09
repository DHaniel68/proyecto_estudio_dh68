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
    "tipo": "barras | torta | linea | dispersion | poligono | histograma | boxplot | figura_plana",
    "titulo": "Título descriptivo de la gráfica",
    "eje_x": "Nombre de la variable independiente con unidades",
    "eje_y": "Nombre de la variable dependiente con unidades",
    "categorias": ["Cat 1", "Cat 2", "Cat 3", "Cat 4"],
    "valores": [12, 18, 25, 30],
    "x_valores": [1, 2, 3, 4],
    "y_valores": [5, 9, 14, 20],
    "vertices": [[0, 0, "A(0,0)"], [4, 0, "B(4,0)"], [0, 3, "C(0,3)"]],
    "limites": [0, 10, 20, 30, 40],
    "frecuencias": [4, 9, 12, 5],
    "grupos": {"Grupo A": {"min": 10, "q1": 20, "mediana": 25, "q3": 35, "max": 50}, "Grupo B": {"min": 8, "q1": 14, "mediana": 18, "q3": 24, "max": 30}},
    "figura": "rectangulo | cuadrado | triangulo | circulo | trapecio | cuadrado_circulo",
    "medidas": {"base": 8, "altura": 5},
    "unidad": "cm",
    "sombrear": "interior | exterior"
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
- Si tipo == 'linea': usa 'x_valores' y 'y_valores'.
- Si tipo == 'dispersion': usa 'x_valores' y 'y_valores'.
- Si tipo == 'poligono': usa 'vertices'.
- Si tipo == 'histograma': usa 'limites' (una más que las frecuencias) y 'frecuencias'.
- Si tipo == 'boxplot': usa 'grupos' con 'min', 'q1', 'mediana', 'q3' y 'max' por grupo.
- Si tipo == 'figura_plana': usa 'figura', 'medidas', 'unidad' y 'sombrear'.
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
            tipo_forzado = random.choice([
                "poligono (plano cartesiano con vértices cerrados)",
                "figura_plana (figura plana acotada con región sombreada y medidas, con una incógnita x cuando convenga)",
            ])
            if tipo_forzado.startswith("poligono"):
                instruccion_tipo = 'Usa OBLIGATORIAMENTE "tipo": "poligono" y "vertices": [[x1, y1, "A(x1,y1)"], [x2, y2, "B(x2,y2)"], ...]. PROHIBIDO usar barras.'
            else:
                instruccion_tipo = (
                    'Usa OBLIGATORIAMENTE "tipo": "figura_plana" con "figura" (una de: "rectangulo", "cuadrado", "triangulo", "circulo", "trapecio", "cuadrado_circulo"), '
                    '"medidas" (rectangulo: base y altura; cuadrado: lado; triangulo: base y altura; circulo: radio; trapecio: base_mayor, base_menor y altura; cuadrado_circulo: lado), '
                    '"unidad" ("cm" o "m") y "sombrear" ("interior" o "exterior"). '
                    'Si el problema pide hallar una incógnita, escribe "x" como valor de esa medida y da el área o el perímetro en el enunciado. '
                    'Usa medidas enteras y, si hay círculos, expresa los resultados en términos de π. PROHIBIDO usar barras.'
                )
        elif "variacional" in eje_lower or "algebra" in eje_lower or "func" in eje_lower:
            tipo_forzado = random.choice(["linea (función o tendencia continua)", "dispersion (nube de puntos)"])
            instruccion_tipo = f'Usa OBLIGATORIAMENTE "tipo": "{tipo_forzado.split()[0]}" con "x_valores" y "y_valores". PROHIBIDO usar barras.'
        else:
            tipo_forzado = random.choice([
                "tabla_doble (tabla de doble entrada con 3 a 4 columnas y 2 a 4 filas, incluyendo una columna de dato distractor invariante como en pruebas ICFES/CNSC)",
                "tabla_frecuencia (tabla de frecuencias con datos agrupados o categorías donde falta completar una frecuencia absoluta, relativa o porcentual)",
                "histograma (datos agrupados en intervalos de igual ancho)",
                "boxplot (diagrama de caja y bigotes con cuartiles Q1, Q2 y Q3)",
                "torta (distribución porcentual circular)",
                "linea (serie temporal)",
                "dispersion (correlación de variables)",
            ])
            if tipo_forzado.startswith("tabla"):
                instruccion_tipo = (
                    'Usa OBLIGATORIAMENTE "grafica": null y añade en la raíz del JSON la clave '
                    '"tabla": {"titulo": "...", "columnas": ["Col1", "Col2", "Col3"], "filas": [["Fila1", 10, 20], ["Fila2", 30, 40]]}. '
                    'Cada fila debe tener exactamente tantos elementos como columnas. '
                    'Diseña distractores basados en promedios simples o sumas directas de porcentajes.'
                )
            elif tipo_forzado.startswith("histograma"):
                instruccion_tipo = (
                    'Usa OBLIGATORIAMENTE "tipo": "histograma" con "limites" (extremos de clase, siempre una cantidad más que las frecuencias, por ejemplo [0, 10, 20, 30, 40]) '
                    'y "frecuencias" (por ejemplo [4, 9, 12, 5]). Todas las clases deben tener el mismo ancho. '
                    'En "eje_x" escribe la variable con sus unidades y en "eje_y" escribe "Frecuencia". '
                    'Diseña distractores basados en confundir frecuencia con límite de clase o en leer una sola barra.'
                )
            elif tipo_forzado.startswith("boxplot"):
                instruccion_tipo = (
                    'Usa OBLIGATORIAMENTE "tipo": "boxplot" y "grupos": {"Grupo A": {"min": 10, "q1": 20, "mediana": 25, "q3": 35, "max": 50}, "Grupo B": {...}} '
                    'con 2 o 3 grupos y valores coherentes (min <= q1 <= mediana <= q3 <= max). '
                    'NO escribas los cuartiles en el enunciado: el aspirante debe leerlos en la gráfica. '
                    'Diseña distractores basados en confundir la mediana con el promedio o el rango con el rango intercuartílico.'
                )
            else:
                instruccion_tipo = f'Usa OBLIGATORIAMENTE "tipo": "{tipo_forzado.split()[0]}". PROHIBIDO usar diagramas de barras en esta pregunta.'
        return (
            PROMPT_MATEMATICAS_GRAFICO_CNSC
            + f"\nEnfoca especialmente esta pregunta en el eje: {eje_graf}."
            + f"\nREPRESENTACIÓN VISUAL OBLIGATORIA: Debes construir el problema alrededor de un recurso de tipo {tipo_forzado}. {instruccion_tipo}"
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