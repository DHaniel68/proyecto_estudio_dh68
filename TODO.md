# Lista de Tareas (Roadmap) - Simulador CNSC 2027

## Fase 1: Entorno y Conexión Base (COMPLETADA)
- [x] Verificar herramientas locales (Windows 10, VS Code, Docker Desktop, Python 3.12).
- [x] Obtener API Key gratuita en Google AI Studio (`GEMINI_API_KEY`) y guardar en `.env`.
- [x] Crear `requirements.txt`, `ARCHITECTURE.md` y `TODO.md`.
- [x] Crear `perfiles_cnsc.py` (roles expertos por competencia CNSC + regla de autocontención).
- [x] Crear `app.py` (conectado a `gemini-3.5-flash-lite`, interfaz interactiva tipo SIMO).

## Fase 2: Motor Documental (RAG con Leyes del MEN) - COMPLETADA
- [x] Crear carpeta `/documentos_men` y cargar 4 PDF oficiales (Ley 115, Decreto 1278, Res. 3842 de 2022, Anexo Técnico CNSC 2026).
- [x] Programar `motor_rag.py` y conectarlo con `app.py` (con respaldo automático contra errores 503).

## Fase 3: Docker y Despliegue Gratuito en la Nube (Acceso Celular Android) - EN CURSO
- [x] Crear `Dockerfile` y `.dockerignore` y probar contenedor localmente en Docker Desktop (`http://localhost:7860`).
- [ ] Paso 3.3: Subir proyecto a repositorio privado en GitHub (sin `.env`).
- [ ] Paso 3.4: Desplegar gratis en Streamlit Community Cloud y configurar `GEMINI_API_KEY` en Secrets.
- [ ] Paso 3.5: Instalar como App (PWA) en celular Android y realizar pruebas de mejora.
