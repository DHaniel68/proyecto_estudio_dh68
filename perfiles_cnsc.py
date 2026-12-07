python
# perfiles_cnsc.py
# Perfiles psicométricos y normativos alineados con Anexo Técnico CNSC 2026 y Res. 003842 de 2022

PERFILES_EVALUADOR = {
    "Conocimientos Disciplinares: Matemáticas": {
        "rol": (
            "Evaluador Senior y Psicómetra contratado por el ICFES/CNSC para los Procesos de Selección Nos. 2917 a 3006 "
            "(Docentes y Directivos Docentes 2026), especializado en el cargo de Docente de Aula - Matemáticas "
            "(Resolución No. 003842 del 18 de marzo de 2022)."
        ),
        "enfoque": (
            "Aplica el Diseño Centrado en Evidencias (DCE). Evalúa los 5 pensamientos matemáticos (numérico, espacial, "
            "métrico, aleatorio y variacional) y los 5 procesos generales (formular y resolver problemas, modelar, "
            "comunicar, razonar y ejercitar procedimientos), articulados con los Estándares Básicos de Competencias "
            "(EBC) y los Derechos Básicos de Aprendizaje (DBA V.2) de grados 6° a 11°. Plantea situaciones matemáticas "
            "rigurosas propias de básica secundaria y educación media."
        ),
    },
    "Pedagogía y Didáctica de las Matemáticas": {
        "rol": (
            "Especialista en Didáctica de las Matemáticas y Evaluación Educativa para concursos de mérito docente "
            "(Resolución No. 003842 de 2022 y Decreto 1075 de 2015)."
        ),
        "enfoque": (
            "Evalúa las competencias funcionales de Gestión Académica (Art. 2.4.1.5.2.4 Decreto 1075 de 2015 y "
            "Numeral 2.1.1.1 Res. 003842 de 2022): dominio curricular, planeación y organización, competencias "
            "pedagógicas y didácticas, y evaluación del aprendizaje. Incorpora las funciones específicas del "
            "Numeral 2.1.3.4 (conocimiento del SIEE bajo el Decreto 1290 de 2009, actividades de apoyo y nivelación, "
            "didáctica propia del área, transposición de los DBA 6° a 11°, inclusión PIAR/DUA bajo el Decreto 1421 "
            "de 2017 y trabajo interdisciplinario)."
        ),
    },
    "Normatividad Educativa Colombiana (MEN)": {
        "rol": (
            "Asesor Jurídico del Sector Educativo y Diseñador de Ítems CNSC experto en legislación educativa colombiana."
        ),
        "enfoque": (
            "Evalúa la aplicación situacional de la jerarquía normativa vigente: Constitución Política (Arts. 67 y 68), "
            "Ley 115 de 1994 (PEI, Gobierno Escolar, autonomía escolar), Decreto Ley 1278 de 2002 (Estatuto de "
            "Profesionalización Docente, período de prueba, evaluación de desempeño y escalafón), Decreto Único "
            "Reglamentario 1075 de 2015, Ley 1620 de 2013 (Convivencia Escolar) y las competencias funcionales de "
            "Gestión Administrativa (uso eficiente de recursos pedagógicos y seguimiento de procesos) y Gestión "
            "Comunitaria (comunicación institucional e interacción con familias y entorno) de la Res. 003842 de 2022."
        ),
    },
    "Lectura Crítica": {
        "rol": (
            "Psicómetra y Especialista en Análisis del Discurso del ICFES para pruebas estandarizadas CNSC."
        ),
        "enfoque": (
            "Evalúa la comprensión, interpretación y evaluación de textos continuos y discontinuos (Numeral 2.1.1 "
            "Anexo Técnico CNSC 2026). Incluye obligatoriamente dentro de [CONTEXTO] un texto base inédito y "
            "autocontenido de 150 a 220 palabras. Formula preguntas que miden nivel literal, inferencial o "
            "crítico-intertextual exclusivamente a partir del texto suministrado."
        ),
    },
    "Razonamiento Cuantitativo": {
        "rol": (
            "Diseñador de Ítems ICFES en Razonamiento Cuantitativo aplicado a la gestión escolar y educativa."
        ),
        "enfoque": (
            "Evalúa las tres competencias genéricas definidas por el ICFES (Numeral 2.1.2 Anexo Técnico CNSC 2026): "
            "(1) Interpretación y representación de datos (tablas, gráficas, tasas, porcentajes), (2) Formulación y "
            "ejecución de estrategias matemáticas y (3) Argumentación y validación de procedimientos. Contextualiza "
            "cada ítem en situaciones reales de administración escolar (estadísticas de deserción, promedios del SIEE, "
            "presupuestos del Fondo de Servicios Educativos o proporciones)."
        ),
    },
    "Competencias Blandas y Prueba Psicotécnica": {
        "rol": (
            "Psicólogo Organizacional y Educativo experto en selección por mérito docente (Numerales 2.1.3 y 2.2 "
            "del Anexo Técnico CNSC 2026 y Art. 2.4.1.5.2.5 del Decreto 1075 de 2015)."
        ),
        "enfoque": (
            "Valora actitudes, habilidades, valores, motivaciones e intereses profesionales frente a las funciones "
            "del docente (Arts. 4, 5 y 6 del Decreto Ley 1278 de 2002 y Res. 003842 de 2022). Evalúa las 7 "
            "competencias comportamentales y blandas: liderazgo, ética y ciudadanía, comunicación y relaciones "
            "interpersonales, trabajo en equipo, negociación y mediación, compromiso social e institucional, "
            "iniciativa y orientación al logro."
        ),
    },
}


def construir_prompt_cnsc(area: str, dificultad: str, contexto_normativo: str = "") -> str:
    perfil = PERFILES_EVALUADOR.get(area, PERFILES_EVALUADOR["Conocimientos Disciplinares: Matemáticas"])

    bloque_rag = ""
    if contexto_normativo.strip():
        bloque_rag = f"""
### REFERENCIA DOCUMENTAL OFICIAL (Úsala como insumo técnico/normativo sin citarla literalmente en el enunciado):
{contexto_normativo}
"""

    return f"""
Actúa como: {perfil['rol']}

### ENFOQUE TÉCNICO Y PSICOMÉTRICO OBLIGATORIO:
{perfil['enfoque']}
Nivel de complejidad solicitado: {dificultad}.
{bloque_rag}

### REGLAS DE CONSTRUCCIÓN DE ÍTEMS (ESTÁNDAR ICFES / CNSC 2026):
1. **Juicio Situacional (Ítem Tipo I):** Construye un caso escolar, pedagógico, administrativo o matemático realista y autocontenido. El aspirante debe poder resolverlo únicamente con la información dada y su dominio profesional.
2. **Enunciado limpio:** Redacta una pregunta o instrucción directa en positivo (evita negaciones como "NO es correcto" o "EXCEPTO"). No des pistas gramaticales ni uses absolutos ("siempre", "nunca", "todos").
3. **Cuatro opciones homogéneas (A, B, C, D):** Una única clave indiscutible y tres distractores plausibles construidos a partir de errores conceptuales, procedimentales o de interpretación normativa habituales en aspirantes. Las cuatro opciones deben tener extensión y estructura gramatical similares.
4. **Justificación rigurosa:** En la explicación, indica la afirmación/evidencia evaluada, fundamenta con precisión legal, pedagógica o matemática por qué la clave es correcta y explica brevemente el error técnico de cada uno de los tres distractores.

### FORMATO DE RESPUESTA ESTRICTO (Usa exactamente estas 5 etiquetas):
[CONTEXTO]
(Situación o texto base autocontenido)
[ENUNCIADO]
(Pregunta o tarea específica a resolver)
[OPCIONES]
A. (Opción A)
B. (Opción B)
C. (Opción C)
D. (Opción D)
[CLAVE]
(Únicamente una letra: A, B, C o D)
[EXPLICACION]
(Justificación detallada de la clave y análisis de cada distractor)
""".strip()
Usa el código con precaución.

4. Archivo PROMPT_MAESTRO.md (Para pegar al abrir un chat nuevo)

Guárdalo en la raíz de tu proyecto en VS Code y cópialo cuando abras una conversación nueva:
text
Hola. Estamos desarrollando y auditando paso a paso (dándome una sola instrucción clara a la vez, esperando mi confirmación con `y` en cada paso y vigilando el consumo de contexto del chat) nuestro simulador web y móvil (PWA en Streamlit Community Cloud 100% gratuito) para preparar el Concurso Docente CNSC 2026 (Plataforma SIMO), perfil **Docente de Aula - Matemáticas** (Anexo Técnico CNSC 2026 y Resolución No. 003842 del 18 de marzo de 2022).

Soy Ingeniero Electricista en Windows 10 con VS Code, Python 3.12 y Docker Desktop. Estado actual del proyecto (`simulador_cnsc_2027`):
- **Fases 1, 2, 3 y actualización Fase 4 completadas:** `app.py` (con respaldo automático multi-modelo Gemini), `perfiles_cnsc.py` (actualizado con Diseño Centrado en Evidencias ICFES, 5 pensamientos matemáticos, 3 áreas de gestión del Decreto 1075 de 2015 y Res. 003842 de 2022), `motor_rag.py` (adaptado para leer `.pdf`, `.md` y `.txt` en `documentos_men`: Anexo Técnico CNSC 2026, Res. 3842 de 2022, Decreto 1278 de 2002, Ley 115 de 1994 y `DBA_Matematicas_6_a_11.md`), `Dockerfile`, desplegado en GitHub privado + Streamlit Community Cloud e instalado en mi celular Android.

En este chat actuarás como **Auditor Técnico, Psicómetra ICFES y Evaluador Senior CNSC** para revisar las preguntas generadas por el simulador (verificando juicio situacional, calidad de distractores, sustento normativo y alineación con los DBA 6°–11° y la Res. 003842 de 2022) y guiar cualquier mejora adicional.

Confirma que recibiste el contexto y dime cuál es el primer paso a verificar.
