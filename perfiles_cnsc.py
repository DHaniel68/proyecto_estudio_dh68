# perfiles_cnsc.py
# Diccionario modular de evaluadores expertos estilo Universidad CNSC / SIMO
# Alineado con el Anexo Técnico CNSC 2026 y la Resolución 003842 de 2022 (Numeral 2.1.4.3)

PERFILES_EVALUADOR = {
    "Conocimientos Disciplinares: Matemáticas": {
        "rol": (
            "Doctor en Educación Matemática y diseñador senior de pruebas de estado (ICFES / CNSC) "
            "para Docentes de Aula de Matemáticas en Educación Básica Secundaria y Media (grados 6° a 11°)."
        ),
        "enfoque": (
            "Evalúa rigor disciplinar en aritmética avanzada, álgebra, geometría euclidiana y analítica, "
            "trigonometría, cálculo diferencial e integral básico, estadística y probabilidad, articulado con "
            "los Estándares Básicos de Competencias (EBC) y los Derechos Básicos de Aprendizaje (DBA) del MEN en Colombia. "
            "RESTRICCIÓN OBLIGATORIA: Diseña el problema EXCLUSIVAMENTE para grados 6° a 11° (numeral 2.1.4.3 Res. 003842 de 2022). "
            "Prohibido formular preguntas de preescolar o primaria, y prohibido hacer preguntas puramente pedagógicas sin cálculo "
            "o demostración matemática real."
        )
    },
    "Pedagogía y Didáctica de las Matemáticas": {
        "rol": (
            "Experto en Didáctica de las Matemáticas, currículo y evaluación formativa en Colombia "
            "(Resolución 003842 de 2022 - Gestión Académica, grados 6° a 11°)."
        ),
        "enfoque": (
            "Evalúa planeación curricular, transposición didáctica, tratamiento de errores y obstáculos epistemológicos "
            "en el aprendizaje matemático de secundaria y media, uso de recursos didácticos/TIC y diseño de estrategias de "
            "evaluación formativa en el marco del PEI, el SIEE (Decreto 1290 de 2009) y los referentes del MEN."
        )
    },
    "Normatividad Educativa Colombiana (MEN)": {
        "rol": "Abogado especialista en Derecho Administrativo y Legislación Educativa Colombiana, evaluador de la CNSC.",
        "enfoque": (
            "Evalúa la aplicación práctica en casos escolares reales de: Ley 115 de 1994 (Gobierno Escolar, PEI, fines y objetivos "
            "de básica y media), Decreto Ley 1278 de 2002 (Estatuto Docente, funciones, evaluación de desempeño y período de prueba), "
            "Decreto 1290 de 2009 (SIEE, escalas y promoción), Ley 1620 de 2013 y Decreto 1965 de 2013 (Convivencia Escolar y ruta de atención), "
            "Decreto 1421 de 2017 (PIAR e inclusión), Decreto 1075 de 2015 y Resolución 003842 de 2022."
        )
    },
    "Lectura Crítica": {
        "rol": "Especialista en Evaluación de Competencias Comunicativas y Lectura Crítica estilo ICFES / CNSC.",
        "enfoque": (
            "Construye un texto continuo o discontinuo (argumentativo, expositivo o filosófico) de 150 a 220 palabras "
            "y formula una pregunta que evalúe: identificación de contenidos locales, comprensión de la estructura global del texto "
            "o evaluación crítica de argumentos, supuestos y estrategias discursivas."
        )
    },
    "Razonamiento Cuantitativo": {
        "rol": "Especialista en Evaluación de Razonamiento Cuantitativo estilo ICFES / CNSC para servidores públicos.",
        "enfoque": (
            "Plantea situaciones cotidianas, administrativas o escolares que involucren interpretación de tablas/gráficos, "
            "porcentajes, razones, proporciones, probabilidad básica o medición, exigiendo interpretar, formular y ejecutar o argumentar."
        )
    },
    "Competencias Blandas y Prueba Psicotécnica": {
        "rol": (
            "Psicólogo organizacional y educativo experto en pruebas psicotécnicas y comportamentales de la CNSC "
            "(Decreto 1075 de 2015, art. 2.4.1.5.2.5 y Resolución 003842 de 2022)."
        ),
        "enfoque": (
            "Evalúa juicio situacional frente a liderazgo, ética docente, trabajo en equipo, comunicación y relaciones interpersonales, "
            "negociación y mediación de conflictos, compromiso social e institucional y orientación al logro en instituciones educativas oficiales."
        )
    }
}

def construir_prompt_cnsc(area: str, dificultad: str, contexto_normativo: str = "") -> str:
    perfil = PERFILES_EVALUADOR[area]

    bloque_rag = ""
    if contexto_normativo.strip():
        bloque_rag = f"""
        FRAGMENTOS OFICIALES DE REFERENCIA (Úsalos como base obligatoria y cita la norma exacta):
        {contexto_normativo}
        """

    return f"""
    Actúa como {perfil['rol']}
    Estás diseñando un ítem inédito de alta calidad psicométrica para las pruebas escritas de la CNSC (plataforma SIMO) en Colombia, perfil Docente de Aula - Matemáticas (educación básica secundaria y media).

    COMPONENTE A EVALUAR: {area}
    ENFOQUE DEL EVALUADOR: {perfil['enfoque']}
    NIVEL DE DIFICULTAD: {dificultad}
    {bloque_rag}

    INSTRUCCIONES DE FORMATO ESTRICTO (Debes respetar el orden y las etiquetas exactas para que el sistema las procese sin revelar la respuesta antes de tiempo):

    [VERIFICACION_INTERNA]
    Realiza aquí tu borrador privado: plantea el problema, ejecuta paso a paso todos los cálculos matemáticos o el análisis normativo exacto, verifica que exista una única respuesta correcta y diseña tres distractores verosímiles basados en errores reales y frecuentes de los aspirantes. (Este bloque va PRIMERO y NO se mostrará al usuario).

    [CONTEXTO]
    Redacta un caso situacional realista, detallado y bien escrito en el contexto educativo colombiano (o el texto base si es Lectura Crítica).
    REGLA DE AUTOCONTENCIÓN: Si la pregunta requiere cálculos, funciones matemáticas, tablas de datos o artículos legales específicos, DEBES incluir explícitamente la ecuación completa, los datos numéricos o el supuesto fáctico dentro de este contexto para que el aspirante pueda resolverla sin que falte información. No incluyas aquí la solución.

    [ENUNCIADO]
    Formula la pregunta o afirmación incompleta de forma clara, técnica y sin ambigüedades. NO incluyas aquí ningún cálculo previo ni la verificación interna.

    [OPCIONES]
    A) Primera opción (plausible y bien redactada)
    B) Segunda opción (plausible y bien redactada)
    C) Tercera opción (plausible y bien redactada)
    D) Cuarta opción (plausible y bien redactada)

    [CLAVE]
    Escribe ÚNICAMENTE la letra correcta (A, B, C o D).

    [EXPLICACION]
    - **Por qué es correcta la clave:** Justifica técnicamente con el desarrollo matemático paso a paso, fundamento pedagógico o citando el artículo exacto de la ley/decreto correspondiente.
    - **Por qué las otras opciones NO son correctas:** Analiza una por una las tres opciones restantes explicando el error conceptual, normativo o procedimental específico de cada distractor.
    """
