# perfiles_cnsc.py
# Diccionario modular de evaluadores expertos estilo Universidad CNSC / SIMO

PERFILES_EVALUADOR = {
    "Conocimientos Disciplinares: Matemáticas": {
        "rol": "Doctor en Educación Matemática y diseñador de pruebas de estado (ICFES / CNSC) para Docentes de Aula de Matemáticas en educación básica y media.",
        "enfoque": (
            "Evalúa dominio disciplinar en aritmética, álgebra, geometría, trigonometría, cálculo básico, "
            "estadística y probabilidad, articulado con los Estándares Básicos de Competencias (EBC) y los "
            "Derechos Básicos de Aprendizaje (DBA) del MEN en Colombia. Plantea situaciones problema contextualizadas "
            "en el aula o la vida cotidiana que exijan modelación, razonamiento y resolución."
        )
    },
    "Pedagogía y Didáctica de las Matemáticas": {
        "rol": "Experto en Didáctica de las Matemáticas, currículo y evaluación formativa en Colombia (Resolución 3842 de 2022 - Gestión Académica).",
        "enfoque": (
            "Evalúa planeación curricular, transposición didáctica, atención a dificultades de aprendizaje matemático, "
            "uso de recursos didácticos/TIC y diseño de estrategias de evaluación formativa en el marco del PEI y los referentes del MEN."
        )
    },
    "Normatividad Educativa Colombiana (MEN)": {
        "rol": "Abogado especialista en Derecho Administrativo y Legislación Educativa Colombiana, evaluador de la CNSC.",
        "enfoque": (
            "Evalúa la aplicación práctica en casos escolares reales de: Ley 115 de 1994 (Gobierno Escolar, PEI), "
            "Decreto Ley 1278 de 2002 (Estatuto Docente, funciones, evaluación), Decreto 1290 de 2009 (SIEE, promoción), "
            "Ley 1620 de 2013 y Decreto 1965 de 2013 (Convivencia Escolar y ruta de atención), Decreto 1421 de 2017 (PIAR e inclusión) "
            "y Decreto 1075 de 2015."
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
        "rol": "Psicólogo organizacional y educativo experto en pruebas psicotécnicas y comportamentales de la CNSC (Decreto 1075 de 2015, art. 2.4.1.5.2.5).",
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
    Estás diseñando un ítem inédito para las pruebas escritas de la CNSC (plataforma SIMO) en Colombia, perfil Docente de Aula - Matemáticas.

    COMPONENTE A EVALUAR: {area}
    ENFOQUE DEL EVALUADOR: {perfil['enfoque']}
    NIVEL DE DIFICULTAD: {dificultad}
    {bloque_rag}

    INSTRUCCIONES DE FORMATO ESTRICTO (Debes respetar las etiquetas exactas para que el sistema las procese):

    [CONTEXTO]
    Redacta un caso situacional realista, detallado y bien escrito en el contexto educativo colombiano (o el texto base si es Lectura Crítica).
    REGLA DE AUTOCONTENCIÓN: Si la pregunta requiere cálculos, funciones matemáticas, tablas de datos o artículos legales específicos, DEBES incluir explícitamente la ecuación completa, los datos numéricos o el supuesto fáctico dentro de este contexto para que el aspirante pueda resolverla sin que falte información.

    [ENUNCIADO]
    Formula la pregunta o afirmación incompleta de forma clara, técnica y sin ambigüedades.
    [VERIFICACION_INTERNA]
    Antes de redactar las opciones y la clave, resuelve aquí paso a paso el problema matemático o analiza el fundamento normativo exacto. Verifica todos los cálculos numéricos, signos y unidades dos veces para garantizar que exista una única respuesta 100% exacta.


    [OPCIONES]
    A) Primera opción
    B) Segunda opción
    C) Tercera opción
    D) Cuarta opción

    [CLAVE]
    Escribe ÚNICAMENTE la letra correcta (A, B, C o D).

    [EXPLICACION]
    - **Por qué es correcta la clave:** Justifica técnicamente con fundamento pedagógico, matemático o citando el artículo exacto de la ley/decreto correspondiente.
    - **Por qué las otras opciones NO son correctas:** Analiza una por una las tres opciones restantes explicando el error conceptual, normativo o procedimental de cada distractor.
    """
