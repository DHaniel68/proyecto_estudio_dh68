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


# Traspaso del proyecto (diciembre 2026)

Proyecto: Simulador Concurso Docente CNSC 2026 (proyecto_estudio_dh68)
Entorno: Windows, VS Code, Python 3.13, Streamlit + Gemini (google.generativeai), GitHub (main), Streamlit Cloud.
Ejecutar local: python -m streamlit run app.py
Subir: git add app.py perfiles_cnsc.py generador_graficos.py / git commit -m "..." / git push
Forma de trabajo: UN paso a la vez, archivos completos listos para pegar (Ctrl+A, Ctrl+V), esperar mi imagen o "y".
Nombre de los chats: SimCNSC 01, SimCNSC 02, ... (cada uno continúa al anterior).

## Hecho (último push b8b3c2c; la nube ya lo corre tras reiniciarla)
- perfiles_cnsc.py: sorteo de recursos (tablas doble/frecuencia, histograma, boxplot, torta, línea, dispersión; en geometría: polígono y figura_plana).
- app.py: mostrar_tabla y mostrar_recurso_visual con st.table, clave "tabla" guardada en simulacro y banco de errores; _leer_api_key sin aviso rojo de secrets.
- generador_graficos.py: histograma, boxplot (grupos con min/q1/mediana/q3/max o datos crudos), figura_plana (rectángulo, cuadrado, triángulo, círculo, trapecio, cuadrado con círculo inscrito).

## Pendiente (en este orden)
A. Errores: 1) reintento automático si Gemini devuelve JSON roto; 2) limpiar claves como "q1\n" en el boxplot; 3) intervalos [a, b[ en tablas; 4) quitar números de ejemplo copiados del prompt; 5) contextos repetidos (residuos, horas de estudio); 6) justificaciones que omiten un distractor.
B. Cobertura según evidencia (tesis Duque 2022 sobre Saber 9.° y marcos ICFES): devolver las barras (simples, con tabla, apiladas) al sorteo; bajar peso de histograma, boxplot, dispersión y figuras; agregar árbol, Venn y tabulación de funciones.
C. Calidad: validadores en código; agentes (Resolutor ciego, Auditor normativo con documentos MEN vía motor_rag.py y documentos_men, Profesor a demanda con botón); rotular "ítems de práctica no validados".
D. Interfaz: nota "no está a escala" con incógnitas, títulos recortados, reloj automático, guardar Banco de Errores en JSON.
E. Técnico: migrar a google.genai, crear .gitignore y sacar __pycache__, corregir el correo de git (dhaniel68@https://github.com no es válido).
F. Fases siguientes: ingesta de cuadernillos PDF/JPG, calculadora de antecedentes, versión offline.

## Notas
- Los ítems son de práctica estilo ICFES/CNSC, no validados; las citas de DBA que escribe Gemini no están verificadas.
- No hay evidencia pública de frecuencia de recursos en los concursos docentes; el único conteo hallado es de Saber 9.° (Duque Campos, 2022).
- Siguiente paso: A1, reintento automático cuando Gemini devuelve JSON roto.