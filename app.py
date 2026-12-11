import json
import os
import re
import time
import pandas as pd
import streamlit as st
import google.generativeai as genai

from perfiles_cnsc import PERFILES_CONCURSO_DOCENTE, obtener_prompt_cnsc
from generador_graficos import generar_figura_cnsc

st.set_page_config(
    page_title="Simulador Docente CNSC - Análisis Gráfico",
    page_icon="📊",
    layout="centered",
)


def inicializar_estado():
    defaults = {
        "caso_actual": None,
        "nivel_idx": 0,
        "respuesta_enviada": False,
        "opcion_elegida": None,
        "banco_errores": [],
        "estadisticas": {"respondidas": 0, "aciertos": 0},
        "sim_activo": False,
        "sim_preguntas": [],
        "sim_respuestas": {},
        "sim_inicio": None,
        "sim_limite_seg": 0,
        "sim_finalizado": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


inicializar_estado()


def _leer_api_key():
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if api_key:
        return api_key
    base = os.path.dirname(os.path.abspath(__file__))
    rutas = [
        os.path.join(os.path.expanduser("~"), ".streamlit", "secrets.toml"),
        os.path.join(base, ".streamlit", "secrets.toml"),
        os.path.join(os.getcwd(), ".streamlit", "secrets.toml"),
    ]
    if any(os.path.exists(r) for r in rutas):
        try:
            return st.secrets.get("GEMINI_API_KEY", "")
        except Exception:
            return ""
    return ""


def configurar_modelo():
    api_key = _leer_api_key()
    if not api_key:
        st.sidebar.warning("⚠️ Configura tu `GEMINI_API_KEY` en Secrets o en la barra lateral.")
        api_key = st.sidebar.text_input("Ingresa tu GEMINI_API_KEY:", type="password")
    if not api_key:
        return None
    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-3.5-flash-lite")

def reparar_json(texto: str) -> str:
    """Quita comas sobrantes antes de } o ] (error frecuente de Gemini)."""
    return re.sub(r",\s*([}\]])", r"\1", texto)


def extraer_json_limpio(texto: str) -> dict:
    texto_limpio = re.sub(r"^```(?:json)?\s*|\s*```$", "", texto.strip(), flags=re.IGNORECASE)
    inicio = texto_limpio.find("{")
    fin = texto_limpio.rfind("}")
    if inicio != -1 and fin != -1:
        texto_limpio = texto_limpio[inicio : fin + 1]
    try:
        return json.loads(texto_limpio, strict=False)
    except json.JSONDecodeError:
        return json.loads(reparar_json(texto_limpio), strict=False)


def generar_item_ia(modelo, area: str, eje: str, intentos: int = 3) -> dict | None:
    ultimo_error = "sin detalle"
    usar_json_mode = True
    for intento in range(1, intentos + 1):
        prompt = obtener_prompt_cnsc(area, eje)
        try:
            if usar_json_mode:
                respuesta = modelo.generate_content(
                    prompt,
                    generation_config={"response_mime_type": "application/json"},
                )
            else:
                respuesta = modelo.generate_content(prompt)
            data = extraer_json_limpio(respuesta.text)
            if isinstance(data, dict) and data.get("niveles"):
                return data
            ultimo_error = "La respuesta no trae el campo 'niveles'."
        except json.JSONDecodeError as e:
            ultimo_error = f"JSON inválido: {e}"
        except Exception as e:
            ultimo_error = str(e)
            usar_json_mode = False
        if intento < intentos:
            time.sleep(1.5)
    st.error(f"No se pudo generar la pregunta tras {intentos} intentos. Último error: {ultimo_error}")
    return None

def registrar_error_si_no_existe(item_completo: dict, nivel_obj: dict, opcion_usuario: str):
    enunciado = nivel_obj.get("enunciado", "")
    ya_guardado = any(e["nivel"]["enunciado"] == enunciado for e in st.session_state.banco_errores)
    if not ya_guardado:
        st.session_state.banco_errores.append({
            "area": item_completo.get("area", ""),
            "eje_tematico": item_completo.get("eje_tematico", ""),
            "fuente_normativa": item_completo.get("fuente_normativa", ""),
            "grafica": item_completo.get("grafica"),
            "tabla": item_completo.get("tabla"),
            "nivel": nivel_obj,
            "tu_respuesta": opcion_usuario,
        })


def mostrar_tabla(tabla: dict):
    """Dibuja una tabla de doble entrada o de frecuencias con st.table."""
    if not tabla or not isinstance(tabla, dict):
        return
    columnas = tabla.get("columnas", [])
    filas = tabla.get("filas", [])
    if not columnas or not filas:
        st.warning("La tabla del caso llegó incompleta.")
        st.json(tabla)
        return

    n_cols = len(columnas)
    filas_ok = []
    for fila in filas:
        if not isinstance(fila, (list, tuple)):
            continue
        fila = list(fila)[:n_cols]
        fila += [""] * (n_cols - len(fila))
        filas_ok.append(fila)

    if not filas_ok:
        st.warning("La tabla del caso no tiene filas válidas.")
        st.json(tabla)
        return

    titulo = tabla.get("titulo")
    if titulo:
        st.markdown(f"**{titulo}**")
    df = pd.DataFrame(filas_ok, columns=[str(c) for c in columnas]).astype(str)
    st.table(df.set_index(df.columns[0]))


def mostrar_recurso_visual(item: dict):
    """Muestra la gráfica (con respaldo JSON si falla) y/o la tabla de un caso."""
    if item.get("grafica"):
        fig = generar_figura_cnsc(item["grafica"])
        if fig:
            st.pyplot(fig, use_container_width=True)
        else:
            st.warning("📊 Datos del caso (representación tabular):")
            st.json(item["grafica"])
    if item.get("tabla"):
        mostrar_tabla(item["tabla"])


st.title("📊 Simulador Concurso Docente CNSC")
st.caption("Estándar Psicométrico ICFES / CNSC • Resolución MEN 003842 • DBA V.2")

modelo = configurar_modelo()

with st.sidebar:
    st.header("⚙️ Configuración de Estudio")
    area_sel = st.selectbox("Área de Evaluación:", list(PERFILES_CONCURSO_DOCENTE.keys()))
    ejes_disponibles = PERFILES_CONCURSO_DOCENTE[area_sel]["ejes"]
    eje_sel = st.selectbox("Eje Temático:", ejes_disponibles)

    st.divider()
    st.subheader("📈 Tu Progreso en Sesión")
    resp_tot = st.session_state.estadisticas["respondidas"]
    aciertos_tot = st.session_state.estadisticas["aciertos"]
    pct = (aciertos_tot / resp_tot * 100) if resp_tot > 0 else 0.0
    col_m1, col_m2 = st.columns(2)
    col_m1.metric("Respondidas", resp_tot)
    col_m2.metric("Efectividad", f"{pct:.0f}%")
    st.metric("Errores por Repasar", len(st.session_state.banco_errores))

tab_practica, tab_simulacro, tab_errores = st.tabs([
    "🎯 Práctica Guiada (Escalera Opcional)",
    "⏱️ Simulacro Cronometrado (10 / 20)",
    f"🔁 Banco de Errores ({len(st.session_state.banco_errores)})",
])

with tab_practica:
    st.info(f"**Referente Normativo:** {PERFILES_CONCURSO_DOCENTE[area_sel]['normativa']}")

    if st.button("🚀 Generar Nueva Situación Problema", type="primary", use_container_width=True):
        if not modelo:
            st.warning("Por favor ingresa tu API Key en la barra lateral.")
        else:
            with st.spinner("Construyendo caso psicométrico y renderizando gráfica..."):
                nuevo_caso = generar_item_ia(modelo, area_sel, eje_sel)
                if nuevo_caso:
                    st.session_state.caso_actual = nuevo_caso
                    st.session_state.nivel_idx = 0
                    st.session_state.respuesta_enviada = False
                    st.session_state.opcion_elegida = None
                    st.rerun()

    caso = st.session_state.caso_actual
    if caso:
        niveles = caso.get("niveles", [])
        idx = min(st.session_state.nivel_idx, len(niveles) - 1)
        nivel_actual = niveles[idx]

        st.markdown("---")
        c_tag1, c_tag2 = st.columns([2, 1])
        c_tag1.markdown(f"**Eje:** {caso.get('eje_tematico', eje_sel)}")
        c_tag2.markdown(f"**Peldaño {idx + 1} de {len(niveles)}**")
        st.caption(f"Nivel: {nivel_actual.get('dificultad', '')} | Competencia: {nivel_actual.get('competencia', '')}")

        mostrar_recurso_visual(caso)

        st.markdown(f"### Pregunta\n{nivel_actual.get('enunciado', '')}")

        opciones = nivel_actual.get("opciones", {})
        etiquetas_opciones = [f"{k}. {v}" for k, v in opciones.items()]

        seleccion = st.radio(
            "Selecciona una opción de respuesta:",
            etiquetas_opciones,
            index=None,
            disabled=st.session_state.respuesta_enviada,
            key=f"radio_practica_{idx}_{hash(nivel_actual.get('enunciado', ''))}",
        )

        if not st.session_state.respuesta_enviada:
            if st.button("✅ Verificar Respuesta", use_container_width=True):
                if not seleccion:
                    st.warning("Marca una opción (A, B, C o D) antes de verificar.")
                else:
                    letra = seleccion.split(".")[0].strip()
                    st.session_state.opcion_elegida = letra
                    st.session_state.respuesta_enviada = True
                    st.session_state.estadisticas["respondidas"] += 1
                    if letra == nivel_actual.get("correcta"):
                        st.session_state.estadisticas["aciertos"] += 1
                    else:
                        registrar_error_si_no_existe(caso, nivel_actual, letra)
                    st.rerun()
        else:
            correcta = nivel_actual.get("correcta")
            elegida = st.session_state.opcion_elegida
            if elegida == correcta:
                st.success(f"🎉 ¡Correcto! La clave es **{correcta}**.")
            else:
                st.error(f"❌ Incorrecto. Marcaste **{elegida}** y la clave correcta es **{correcta}**. (Guardada en tu Banco de Errores).")

            with st.expander("📘 Ver Justificación Psicométrica CNSC / MEN", expanded=True):
                st.write(nivel_actual.get("justificacion", ""))
                st.caption(f"Fuente: {caso.get('fuente_normativa', 'Estándar MEN / CNSC')}")

            st.markdown("#### ¿Cómo deseas continuar?")
            col_b1, col_b2 = st.columns(2)
            with col_b1:
                if idx + 1 < len(niveles):
                    if st.button(
                        f"⬆️ Subir a Nivel {idx + 2}/{len(niveles)} (Más difícil con este recurso)",
                        type="primary",
                        use_container_width=True,
                    ):
                        st.session_state.nivel_idx += 1
                        st.session_state.respuesta_enviada = False
                        st.session_state.opcion_elegida = None
                        st.rerun()
                else:
                    if caso.get("grafica"):
                        tipo_recurso = "esta gráfica"
                    elif caso.get("tabla"):
                        tipo_recurso = "esta tabla"
                    else:
                        tipo_recurso = "este caso"
                    st.info(f"🏆 Completaste el nivel máximo de {tipo_recurso}.")

            with col_b2:
                hay_recurso = bool(caso.get("grafica") or caso.get("tabla"))
                texto_btn = "🔄 Nueva Pregunta / Otro Recurso" if hay_recurso else "🔄 Nueva Situación Problema"
                if st.button(texto_btn, use_container_width=True):
                    if modelo:
                        with st.spinner("Generando nuevo escenario..."):
                            nuevo_caso = generar_item_ia(modelo, area_sel, eje_sel)
                            if nuevo_caso:
                                st.session_state.caso_actual = nuevo_caso
                                st.session_state.nivel_idx = 0
                                st.session_state.respuesta_enviada = False
                                st.session_state.opcion_elegida = None
                                st.rerun()

with tab_simulacro:
    st.subheader("⏱️ Simulacro Oficial Cronometrado (Estilo CNSC / ICFES)")
    st.write("2,5 minutos por pregunta • Diagnóstico automático por eje • Guardado automático de errores.")

    if not st.session_state.sim_activo and not st.session_state.sim_finalizado:
        num_preg = st.radio("Cantidad de preguntas del simulacro:", [10, 20], horizontal=True)
        if st.button(f"▶️ Iniciar Simulacro de {num_preg} Preguntas", type="primary", use_container_width=True):
            if not modelo:
                st.warning("Configura tu API Key en la barra lateral.")
            else:
                preguntas_lote = []
                barra = st.progress(0, text="Generando cuadernillo de examen...")
                for i in range(num_preg):
                    eje_rotativo = ejes_disponibles[i % len(ejes_disponibles)]
                    item = generar_item_ia(modelo, area_sel, eje_rotativo)
                    if item:
                        nivs = item["niveles"]
                        niv_sel = nivs[min(1, len(nivs) - 1)]
                        preguntas_lote.append({
                            "area": item.get("area", area_sel),
                            "eje_tematico": item.get("eje_tematico", eje_rotativo),
                            "fuente_normativa": item.get("fuente_normativa", ""),
                            "grafica": item.get("grafica"),
                            "tabla": item.get("tabla"),
                            "nivel": niv_sel,
                        })
                    barra.progress((i + 1) / num_preg, text=f"Preparando ítem {i + 1} de {num_preg}...")

                if preguntas_lote:
                    st.session_state.sim_preguntas = preguntas_lote
                    st.session_state.sim_respuestas = {}
                    st.session_state.sim_inicio = time.time()
                    st.session_state.sim_limite_seg = len(preguntas_lote) * 150
                    st.session_state.sim_activo = True
                    st.session_state.sim_finalizado = False
                    st.rerun()

    elif st.session_state.sim_activo:
        transcurrido = int(time.time() - st.session_state.sim_inicio)
        restante = max(0, st.session_state.sim_limite_seg - transcurrido)
        mins, segs = divmod(restante, 60)

        col_t1, col_t2 = st.columns([2, 1])
        col_t1.warning(f"⏳ Tiempo restante: **{mins:02d}:{segs:02d}**")
        if col_t2.button("🔄 Actualizar Reloj"):
            st.rerun()

        if restante == 0:
            st.error("⏰ ¡Se agotó el tiempo del simulacro!")
            st.session_state.sim_activo = False
            st.session_state.sim_finalizado = True
            st.rerun()

        for idx_p, preg in enumerate(st.session_state.sim_preguntas):
            st.markdown(f"--- \n#### Pregunta {idx_p + 1} de {len(st.session_state.sim_preguntas)}")
            st.caption(f"Eje: {preg['eje_tematico']}")
            mostrar_recurso_visual(preg)

            niv = preg["nivel"]
            st.write(niv["enunciado"])
            ops = [f"{k}. {v}" for k, v in niv["opciones"].items()]
            resp = st.radio(
                f"Respuesta pregunta {idx_p + 1}:",
                ops,
                index=None,
                key=f"sim_q_{idx_p}",
            )
            if resp:
                st.session_state.sim_respuestas[idx_p] = resp.split(".")[0].strip()

        if st.button("🏁 Finalizar y Calificar Simulacro", type="primary", use_container_width=True):
            st.session_state.sim_activo = False
            st.session_state.sim_finalizado = True
            st.rerun()

    elif st.session_state.sim_finalizado:
        total = len(st.session_state.sim_preguntas)
        correctas = 0
        por_eje = {}

        for idx_p, preg in enumerate(st.session_state.sim_preguntas):
            eje_p = preg["eje_tematico"]
            por_eje.setdefault(eje_p, {"ok": 0, "tot": 0})
            por_eje[eje_p]["tot"] += 1

            niv = preg["nivel"]
            marcada = st.session_state.sim_respuestas.get(idx_p, "Sin responder")
            if marcada == niv["correcta"]:
                correctas += 1
                por_eje[eje_p]["ok"] += 1
            else:
                registrar_error_si_no_existe(preg, niv, marcada)

        puntaje_100 = (correctas / total * 100) if total else 0
        st.success(f"### 📊 Resultado Final: {correctas}/{total} ({puntaje_100:.1f} puntos sobre 100)")

        st.markdown("#### Diagnóstico por Eje Temático")
        for eje_k, datos_e in por_eje.items():
            pct_eje = datos_e["ok"] / datos_e["tot"] * 100
            st.write(f"- **{eje_k}:** {datos_e['ok']}/{datos_e['tot']} ({pct_eje:.0f}%)")

        if st.button("🆕 Preparar Otro Simulacro", use_container_width=True):
            st.session_state.sim_finalizado = False
            st.session_state.sim_preguntas = []
            st.rerun()

with tab_errores:
    st.subheader("🔁 Banco de Repaso de Preguntas Falladas")
    if not st.session_state.banco_errores:
        st.info("Aún no tienes preguntas falladas en esta sesión. ¡Sigue practicando!")
    else:
        st.write("Repasa los ítems que fallaste (con su gráfica o tabla incluida) y márcalos como dominados cuando los resuelvas.")
        for i_err, err in enumerate(list(st.session_state.banco_errores)):
            niv_e = err["nivel"]
            with st.expander(f"❌ Error #{i_err + 1} • {err['area']} ({err['eje_tematico']})"):
                mostrar_recurso_visual(err)
                st.write(niv_e["enunciado"])
                for k_op, v_op in niv_e["opciones"].items():
                    st.write(f"**{k_op}.** {v_op}")
                st.warning(f"Tu respuesta anterior: **{err['tu_respuesta']}** | Clave correcta: **{niv_e['correcta']}**")
                justif_err = niv_e.get("justificacion") or niv_e.get("justificación") or niv_e.get("explicacion") or "Revisa el referente normativo citado."
                st.info(f"**Justificación:** {justif_err}")

                if st.button(f"✅ Marcar Error #{i_err + 1} como Dominado", key=f"del_err_{i_err}"):
                    st.session_state.banco_errores.pop(i_err)
                    st.rerun()