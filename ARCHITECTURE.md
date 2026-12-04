# Arquitectura - Simulador Concurso Docente CNSC 2027 (Docente Aula Matemáticas)

## 1. Objetivo del Sistema
Simulador web interactivo (adaptable a móvil/PWA y nube gratuita) que actúa como evaluador universitario contratado por la CNSC (plataforma SIMO). Genera preguntas inéditas de Juicio Situacional con 4 opciones (A-D) y justifica por qué la clave es correcta y por qué los distractores no lo son.

## 2. Stack Tecnológico (100% Gratuito)
- **Lenguaje:** Python 3.12
- **Interfaz Web / Móvil:** Streamlit (con diseño responsivo)
- **Motor IA:** Google Gemini API (Capa Gratuita - `gemini-2.5-flash`)
- **Base Documental (RAG):** PyPDF sobre carpeta `/documentos_men`
- **Contenedor:** Docker (despliegue local en Windows 10 y nube gratuita en Hugging Face Spaces)

## 3. Estructura Modular del Proyecto
- `app.py`: Interfaz principal tipo SIMO (selector de competencia, pregunta interactiva, validación y retroalimentación).
- `perfiles_cnsc.py`: Prompts especializados por rol (Matemáticas, Normatividad MEN, Pedagogía/Didáctica, Lectura Crítica, Psicotécnico).
- `motor_rag.py`: Lector y buscador de leyes, decretos y referentes del MEN en PDF.
- `/documentos_men/`: Carpeta para almacenar PDF oficiales (Ley 115, Decreto 1278, Decreto 1290, Ley 1620, Decreto 1421, EBC, DBA).
- `Dockerfile` y `requirements.txt`: Empaquetado portable.
