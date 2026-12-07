# motor_rag.py
# Motor documental (RAG ligero) para extraer fragmentos de los PDF oficiales del MEN y la CNSC

import os
import random
import re
from pypdf import PdfReader

CARPETA_DOCS = "documentos_men"

# Palabras clave por componente para buscar fragmentos relevantes dentro de los PDF
PALABRAS_CLAVE_AREA = {
    "Conocimientos Disciplinares: Matemáticas": [
        "matemáticas", "pensamiento", "razonamiento", "modelación", "estándares", "dba", "numérico", "geométrico", "variacional"
    ],
    "Pedagogía y Didáctica de las Matemáticas": [
        "pedagógica", "didáctica", "currículo", "evaluación", "planeación", "aprendizaje", "gestión académica", "pei", "siee"
    ],
    "Normatividad Educativa Colombiana (MEN)": [
        "ley 115", "decreto 1278", "decreto 1290", "decreto 1075", "resolución", "artículo", "funciones", "escalafón", "convivencia"
    ],
    "Lectura Crítica": [
        "lectura", "texto", "argumento", "comprensión", "comunicativa"
    ],
    "Razonamiento Cuantitativo": [
        "puntaje", "porcentaje", "tabla", "cómputo", "ponderación", "escala", "razonamiento"
    ],
    "Competencias Blandas y Prueba Psicotécnica": [
        "comportamentales", "liderazgo", "ética", "trabajo en equipo", "mediación", "conflictos", "comunicación", "compromiso"
    ]
}

def listar_documentos_disponibles() -> list[str]:
    """Devuelve la lista de archivos PDF, MD y TXT cargados en la carpeta documentos_men."""
    if not os.path.exists(CARPETA_DOCS):
        os.makedirs(CARPETA_DOCS)
        return []
    return [f for f in os.listdir(CARPETA_DOCS) if f.lower().endswith((".pdf", ".md", ".txt"))]

def extraer_fragmentos_pdf(ruta_doc: str, tamano_bloque: int = 1200) -> list[str]:
    """Lee un PDF, MD o TXT y lo divide en bloques de texto limpios."""
    bloques = []
    try:
        texto_completo = ""
        nombre_archivo = os.path.basename(ruta_doc)
        if ruta_doc.lower().endswith(".pdf"):
            reader = PdfReader(ruta_doc)
            for idx, page in enumerate(reader.pages):
                contenido = page.extract_text() or ""
                contenido = re.sub(r"\s+", " ", contenido).strip()
                if contenido:
                    texto_completo += f" [Fuente: {nombre_archivo}, Pág. {idx + 1}] {contenido}"
        else:
            with open(ruta_doc, "r", encoding="utf-8") as f:
                contenido = re.sub(r"\s+", " ", f.read()).strip()
                if contenido:
                    texto_completo = f" [Fuente: {nombre_archivo}] {contenido}"

        for i in range(0, len(texto_completo), tamano_bloque):
            fragmento = texto_completo[i:i + tamano_bloque].strip()
            if len(fragmento) > 200:
                bloques.append(fragmento)
    except Exception as e:
        print(f"Error leyendo {ruta_doc}: {e}")
    return bloques

def obtener_contexto_para_pregunta(area: str, max_fragmentos: int = 2) -> tuple[str, list[str]]:
    """
    Busca fragmentos relevantes en los PDF según el área seleccionada.
    Retorna (texto_contexto, lista_de_archivos_usados).
    """
    pdfs = listar_documentos_disponibles()
    if not pdfs:
        return "", []

    palabras = PALABRAS_CLAVE_AREA.get(area, ["docente", "educación", "evaluación"])
    candidatos = []

    for pdf in pdfs:
        ruta = os.path.join(CARPETA_DOCS, pdf)
        bloques = extraer_fragmentos_pdf(ruta)
        for bloque in bloques:
            bloque_lower = bloque.lower()
            puntaje = sum(1 for p in palabras if p in bloque_lower)
            if puntaje > 0:
                candidatos.append((puntaje, pdf, bloque))

    if not candidatos:
        return "", pdfs

    # Ordenar por relevancia y elegir al azar entre los mejores para variar las preguntas
    candidatos.sort(key=lambda x: x[0], reverse=True)
    top_candidatos = candidatos[:15]
    seleccionados = random.sample(top_candidatos, min(max_fragmentos, len(top_candidatos)))

    contexto_final = "\n\n---\n\n".join([item[2] for item in seleccionados])
    archivos_citados = list(set([item[1] for item in seleccionados]))
    
    return contexto_final, archivos_citados
