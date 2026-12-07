# Estado del Proyecto: Simulador Concurso Docente CNSC (SIMO)

- **Perfil:** Docente de Aula - Matemáticas (Educación Básica Secundaria y Media, grados 6° a 11°).
- **Marco Normativo:** Anexo Técnico CNSC 2026 (Procesos 2917 a 3006) y Resolución MEN 003842 de 2022 (numeral 2.1.4.3).
- **Stack Tecnológico:** Python 3.12, Streamlit Cloud (`simulador-cnsc-2027`), Google GenAI SDK (`gemini-3.5-flash-lite`), RAG local sobre carpeta `documentos_men`.

## Componentes Completados y Auditados
1. **`app.py` (Interfaz y Motor de Parseo):**
   - Desplegado en Streamlit Cloud conectado a `DHaniel68/proyecto_estudio_dh68`.
   - Filtro `limpiar_fugas_internas()` implementado para ocultar por completo `[VERIFICACION_INTERNA]` antes de mostrar el enunciado.
   - Métricas de sesión activas (preguntas resueltas, aciertos, puntaje sobre 100) y retroalimentación detallada post-respuesta.
2. **`perfiles_cnsc.py` (Prompts y Perfiles Evaluadores):**
   - **Conocimientos Disciplinares: Matemáticas:** Restringido estrictamente a grados **6° a 11°**, con exigencia de cálculo o demostración matemática real y distractores plausibles. Auditado en 5 iteraciones (100% operativo).
3. **`motor_rag.py` + `documentos_men/`:**
   - Lectura y recuperación de fragmentos de PDFs oficiales (Ley 115 de 1994, Decreto Ley 1278 de 2002, Anexo Técnico 2026, Res. 003842 de 2022).

## Pendientes por Auditar y Calibrar (Siguientes Pasos)
1. **Lectura Crítica** (numeral 2.1 del Anexo Técnico CNSC 2026): Verificar longitud de textos (150–220 palabras), niveles de lectura (literal, inferencial, crítico-intertextual) y calidad de distractores.
2. **Razonamiento Cuantitativo** (numeral 2.1 del Anexo Técnico CNSC 2026): Verificar contextos cotidianos/escolares con tablas o gráficos y evitar repetición con Matemáticas disciplinares.
3. **Pedagogía y Didáctica de las Matemáticas** y **Normatividad Educativa (MEN)**: Verificar precisión de artículos citados (Ley 115, Decreto 1278, Decreto 1290, Ley 1620, Decreto 1421).
4. **Competencias Blandas y Prueba Psicotécnica** (numeral 2.2 del Anexo Técnico CNSC 2026): Verificar ítems de juicio situacional sin respuestas moralmente obvias (liderazgo, ética, trabajo en equipo, ciudadanía).
5. **Instalación como acceso directo / PWA en móvil:** Configurar acceso rápido en pantalla principal del celular para práctica diaria.
