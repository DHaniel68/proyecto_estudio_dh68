import os
import re
import streamlit as st
from google import genai
from dotenv import load_dotenv
from perfiles_cnsc import PERFILES_EVALUADOR, construir_prompt_cnsc
from motor_rag import listar_documentos_disponibles, obtener_contexto_para_pregunta

# Cargar clave API desde .env
load_dotenv()

st.set_page_config(page_title="Simulador CNSC 2027 - Matemáticas", page_icon="🎓", layout="centered")

st.title("🎓 Simulador Concurso Docente CNSC")
st.caption("Evaluador IA estilo SIMO | Perfil: Docente de Aula - Matemáticas (Res. 3842 de 2022)")

# Verificar API Key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or "PEGA_AQUI" in api_key:
    st.error("⚠️ No se encontró una GEMINI_API_KEY válida en el archivo .env")
    st.stop()

client = genai.Client(api_key=api_key)

# Mostrar estado de la base documental en la barra lateral
docs_cargados = listar_documentos_disponibles()
with st.sidebar:
    st.header("📚 Base Documental (RAG)")
    st.write(f"Documentos PDF activos: **{len(docs_cargados)}**")
    usar_rag = st.toggle("Basar preguntas en mis PDF", value=True)
    if docs_cargados:
        with st.expander("Ver archivos cargados"):
            for d in docs_cargados[:20]:
                st.caption(f"📄 {d}")
            if len(docs_cargados) > 20:
                st.caption(f"... y {len(docs_cargados) - 20} más.")

# Inicializar estado de sesión
if "pregunta_actual" not in st.session_state:
    st.session_state.pregunta_actual = None
if "respondido" not in st.session_state:
    st.session_state.respondido = False
if "aciertos" not in st.session_state:
    st.session_state.aciertos = 0
if "total" not in st.session_state:
    st.session_state.total = 0

# Barra superior con métricas de estudio
col1, col2, col3 = st.columns(3)
col1.metric("Preguntas resueltas", st.session_state.total)
col2.metric("Aciertos", st.session_state.aciertos)
porcentaje = round((st.session_state.aciertos / st.session_state.total) * 100, 1) if st.session_state.total > 0 else 0.0
col3.metric("Puntaje simulado", f"{porcentaje} / 100")

st.divider()

# Controles de selección
area = st.selectbox("1. Selecciona el componente a evaluar:", list(PERFILES_EVALUADOR.keys()))
dificultad = st.radio("2. Nivel de complejidad:", ["Medio (Aplicación en aula)", "Alto (Juicio situacional complejo)"], horizontal=True)

def limpiar_fugas_internas(bloque: str) -> str:
    """Elimina cualquier rastro de [VERIFICACION_INTERNA] y asteriscos sueltos."""
    bloque_limpio = re.split(r"\[VERIFICACION_INTERNA\]", bloque, flags=re.IGNORECASE)[0]
    return bloque_limpio.strip().strip("*").strip()

def parsear_respuesta_ia(texto: str):
    """Extrae las secciones estructuradas ocultando por completo [VERIFICACION_INTERNA]."""
    # Descartar cualquier contenido previo a [CONTEXTO]
    if "[CONTEXTO]" in texto:
        texto = texto[texto.index("[CONTEXTO]"):]

    contexto = re.search(r"\[CONTEXTO\](.*?)\[ENUNCIADO\]", texto, re.S)
    enunciado = re.search(r"\[ENUNCIADO\](.*?)\[OPCIONES\]", texto, re.S)
    opciones_raw = re.search(r"\[OPCIONES\](.*?)\[CLAVE\]", texto, re.S)
    clave = re.search(r"\[CLAVE\](.*?)\[EXPLICACION\]", texto, re.S)
    explicacion = re.search(r"\[EXPLICACION\](.*)", texto, re.S)

    if not (contexto and enunciado and opciones_raw and clave and explicacion):
        return None

    opciones_lineas = [line.strip() for line in opciones_raw.group(1).strip().split("\n") if line.strip()]
    
    return {
        "contexto": limpiar_fugas_internas(contexto.group(1)),
        "enunciado": limpiar_fugas_internas(enunciado.group(1)),
        "opciones": opciones_lineas,
        "clave": clave.group(1).strip().upper(),
        "explicacion": explicacion.group(1).strip()
    }

# Botón para generar nueva pregunta
if st.button("✨ Generar Nueva Pregunta CNSC", type="primary", use_container_width=True):
    with st.spinner("Consultando normatividad y redactando caso situacional..."):
        contexto_pdf = ""
        fuentes_usadas = []
        if usar_rag and docs_cargados:
            contexto_pdf, fuentes_usadas = obtener_contexto_para_pregunta(area)

        prompt = construir_prompt_cnsc(area, dificultad, contexto_normativo=contexto_pdf)
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )
            datos = parsear_respuesta_ia(response.text)
            if datos:
                datos["fuentes"] = fuentes_usadas
                st.session_state.pregunta_actual = datos
                st.session_state.respondido = False
            else:
                st.warning("La IA generó la pregunta en formato libre. Intenta generarla de nuevo.")
                st.markdown(response.text)
        except Exception as e:
            st.error(f"Error de conexión con Gemini API: {e}")

# Mostrar pregunta interactiva si existe
if st.session_state.pregunta_actual:
    q = st.session_state.pregunta_actual
    
    if q.get("fuentes"):
        st.caption(f"🔎 Referencia documental consultada: {', '.join(q['fuentes'])}")
    
    st.subheader("📋 Caso / Situación:")
    st.info(q["contexto"])
    
    st.subheader("❓ Enunciado:")
    st.write(f"**{q['enunciado']}**")
    
    seleccion = st.radio(
        "Selecciona tu respuesta:",
        q["opciones"],
        index=None,
        disabled=st.session_state.respondido
    )
    
    if not st.session_state.respondido:
        if st.button("✅ Validar mi Respuesta", use_container_width=True):
            if seleccion is None:
                st.warning("Por favor selecciona una opción (A, B, C o D) antes de validar.")
            else:
                st.session_state.respondido = True
                st.session_state.total += 1
                letra_elegida = seleccion.strip()[0].upper()
                if letra_elegida == q["clave"]:
                    st.session_state.aciertos += 1
                st.rerun()
    
    # Mostrar resultado y retroalimentación solo después de responder
    if st.session_state.respondido and seleccion:
        letra_elegida = seleccion.strip()[0].upper()
        if letra_elegida == q["clave"]:
            st.success(f"🎉 ¡CORRECTO! La clave es la **{q['clave']}**.")
        else:
            st.error(f"❌ INCORRECTO. Marcaste **{letra_elegida}**, pero la clave correcta es la **{q['clave']}**.")
            
        with st.expander("📖 Ver Justificación Legal/Pedagógica y Análisis de Distractores", expanded=True):
            st.markdown(q["explicacion"])
