import matplotlib.pyplot as plt
import numpy as np
from matplotlib import cbook
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle, Polygon, Rectangle


def _extraer_xy(datos_grafica: dict):
    """Extrae listas X e Y sin importar el nombre de clave que use Gemini."""
    x_vals = datos_grafica.get("categorias") or datos_grafica.get("x") or datos_grafica.get("x_valores") or datos_grafica.get("valores_x") or datos_grafica.get("periodos") or []
    y_vals = datos_grafica.get("valores") or datos_grafica.get("y") or datos_grafica.get("y_valores") or datos_grafica.get("valores_y") or []

    puntos = datos_grafica.get("puntos") or datos_grafica.get("puntos_clave") or datos_grafica.get("datos") or datos_grafica.get("pares")
    if (not x_vals or not y_vals) and isinstance(puntos, list):
        x_tmp, y_tmp = [], []
        for p in puntos:
            if isinstance(p, dict):
                px = p.get("x", p.get("periodo", p.get("categoria")))
                py = p.get("y", p.get("valor"))
                if px is not None and py is not None:
                    x_tmp.append(px)
                    y_tmp.append(float(py))
            elif isinstance(p, (list, tuple)) and len(p) >= 2:
                x_tmp.append(p[0])
                y_tmp.append(float(p[1]))
        if x_tmp and y_tmp:
            x_vals, y_vals = x_tmp, y_tmp

    return x_vals, y_vals


def _num(valor, defecto):
    """Convierte a número; si es una incógnita (x, 2x) usa un valor por defecto para dibujar."""
    try:
        return float(valor)
    except (TypeError, ValueError):
        return float(defecto)


def _txt(valor, unidad=""):
    """Texto de una medida: número limpio o incógnita tal cual, con unidad opcional."""
    try:
        texto = f"{float(valor):g}"
    except (TypeError, ValueError):
        texto = str(valor)
    return f"{texto} {unidad}".strip()


def _dibujar_histograma(ax, datos: dict) -> bool:
    frec = datos.get("frecuencias") or datos.get("valores") or datos.get("y_valores") or datos.get("y")
    limites = datos.get("limites")
    etiquetas = datos.get("intervalos") or datos.get("categorias") or datos.get("x_valores") or datos.get("x")
    crudos = datos.get("datos")
    if not (isinstance(crudos, list) and crudos and all(isinstance(v, (int, float)) for v in crudos)):
        crudos = None

    barras = None
    if frec and limites and len(limites) == len(frec) + 1:
        lim = [float(v) for v in limites]
        f = [float(v) for v in frec]
        anchos = [lim[i + 1] - lim[i] for i in range(len(f))]
        barras = ax.bar(lim[:-1], f, width=anchos, align="edge", color="#1f77b4", edgecolor="black", linewidth=0.8)
        ax.set_xticks(lim)
    elif frec and etiquetas and len(etiquetas) == len(frec):
        f = [float(v) for v in frec]
        posiciones = list(range(len(f)))
        barras = ax.bar(posiciones, f, width=1.0, color="#1f77b4", edgecolor="black", linewidth=0.8)
        ax.set_xticks(posiciones)
        ax.set_xticklabels([str(e) for e in etiquetas], fontsize=8.5)
    elif crudos:
        ax.hist(crudos, bins=datos.get("bins") or "auto", color="#1f77b4", edgecolor="black", linewidth=0.8)
        return True
    else:
        return False

    for barra in barras:
        altura = barra.get_height()
        ax.text(barra.get_x() + barra.get_width() / 2.0, altura, f"{altura:g}", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax.margins(y=0.12)
    return True


def _dibujar_boxplot(ax, datos: dict) -> bool:
    grupos = datos.get("grupos")
    if not isinstance(grupos, dict) or not grupos:
        _, y_vals = _extraer_xy(datos)
        if not y_vals:
            return False
        grupos = {"Datos": y_vals}

    estadisticas = []
    for nombre, val in grupos.items():
        if isinstance(val, dict):
            minimo = val.get("min", val.get("minimo"))
            q1 = val.get("q1")
            mediana = val.get("mediana", val.get("median", val.get("q2")))
            q3 = val.get("q3")
            maximo = val.get("max", val.get("maximo"))
            if None in (minimo, q1, mediana, q3, maximo):
                return False
            estadisticas.append({
                "label": str(nombre),
                "whislo": float(minimo),
                "q1": float(q1),
                "med": float(mediana),
                "q3": float(q3),
                "whishi": float(maximo),
                "fliers": [],
            })
        elif isinstance(val, (list, tuple)) and len(val) >= 2:
            e = cbook.boxplot_stats([float(v) for v in val])[0]
            e["label"] = str(nombre)
            estadisticas.append(e)
        else:
            return False

    cajas = ax.bxp(estadisticas, patch_artist=True)
    paleta = ["#9ecae1", "#a1d99b", "#fdae6b", "#bcbddc", "#fc9272"]
    for i, caja in enumerate(cajas["boxes"]):
        caja.set_facecolor(paleta[i % len(paleta)])
        caja.set_edgecolor("black")
    for mediana in cajas["medians"]:
        mediana.set_color("#d62728")
        mediana.set_linewidth(2)
    ax.yaxis.grid(True)
    return True


def _dibujar_figura_plana(ax, datos: dict) -> bool:
    figura = str(datos.get("figura") or datos.get("forma") or "").lower().translate(str.maketrans("áéíóú", "aeiou"))
    m = datos.get("medidas")
    if not isinstance(m, dict):
        m = {}
    u = str(datos.get("unidad") or "")
    sombrear = str(datos.get("sombrear") or "interior").lower()
    sombra = to_rgba("#ff7f0e", 0.5)
    blanco = (1, 1, 1, 1)

    def etiqueta(x, y, texto, ha="center", va="center"):
        ax.text(x, y, texto, ha=ha, va=va, fontsize=10, fontweight="bold")

    # Cuadrado con círculo inscrito (región interior o exterior sombreada)
    if "inscrit" in figura or ("cuadrado" in figura and "circ" in figura):
        lado_t = m.get("lado", m.get("base"))
        L = _num(lado_t, 8)
        sep = L * 0.06
        interior = sombrear != "exterior"
        ax.add_patch(Rectangle((0, 0), L, L, facecolor=blanco if interior else sombra, edgecolor="black", linewidth=1.8))
        ax.add_patch(Circle((L / 2, L / 2), L / 2, facecolor=sombra if interior else blanco, edgecolor="black", linewidth=1.8, zorder=3))
        if lado_t is not None:
            etiqueta(L / 2, -sep, _txt(lado_t, u), va="top")

    elif "trapecio" in figura:
        B_t, b_t, h_t = m.get("base_mayor"), m.get("base_menor"), m.get("altura")
        B = _num(B_t, 10)
        b = _num(b_t, 6)
        h = _num(h_t, 4)
        if b >= B:
            b = B * 0.6
        pad = (B - b) / 2
        sep = max(B, h) * 0.06
        ax.add_patch(Polygon([(0, 0), (B, 0), (B - pad, h), (pad, h)], closed=True, facecolor=sombra, edgecolor="black", linewidth=1.8))
        ax.plot([pad, pad], [0, h], linestyle="--", color="black", linewidth=1)
        if B_t is not None:
            etiqueta(B / 2, -sep, _txt(B_t, u), va="top")
        if b_t is not None:
            etiqueta(B / 2, h + sep, _txt(b_t, u), va="bottom")
        if h_t is not None:
            etiqueta(pad + sep * 0.5, h / 2, _txt(h_t, u), ha="left")

    elif "triang" in figura:
        b_t, a_t = m.get("base"), m.get("altura")
        b = _num(b_t, 8)
        h = _num(a_t, 5)
        es_rect = "rect" in str(datos.get("variante") or "").lower()
        apice = 0.0 if es_rect else b / 2
        sep = max(b, h) * 0.06
        ax.add_patch(Polygon([(0, 0), (b, 0), (apice, h)], closed=True, facecolor=sombra, edgecolor="black", linewidth=1.8))
        if not es_rect:
            ax.plot([apice, apice], [0, h], linestyle="--", color="black", linewidth=1)
        if b_t is not None:
            etiqueta(b / 2, -sep, _txt(b_t, u), va="top")
        if a_t is not None:
            if es_rect:
                etiqueta(-sep, h / 2, _txt(a_t, u), ha="right")
            else:
                etiqueta(apice + sep * 0.5, h / 2, _txt(a_t, u), ha="left")

    elif "circ" in figura:
        r_t, d_t = m.get("radio"), m.get("diametro")
        if r_t is None and d_t is not None:
            r = _num(d_t, 6) / 2
            ax.plot([-r, r], [0, 0], color="black", linewidth=1.5, zorder=4)
            etiqueta(0, r * 0.1, f"d = {_txt(d_t, u)}", va="bottom")
        else:
            r = _num(r_t, 3)
            ax.plot([0, r], [0, 0], color="black", linewidth=1.5, zorder=4)
            if r_t is not None:
                etiqueta(r / 2, r * 0.1, f"r = {_txt(r_t, u)}", va="bottom")
        ax.add_patch(Circle((0, 0), r, facecolor=sombra, edgecolor="black", linewidth=1.8))
        ax.scatter([0], [0], color="black", s=18, zorder=5)

    elif "rect" in figura or "cuadrad" in figura:
        lado_t = m.get("lado")
        base_t = m.get("base", lado_t)
        alt_t = m.get("altura", lado_t)
        b = _num(base_t, 8)
        h = _num(alt_t, b if "cuadrad" in figura else 5)
        sep = max(b, h) * 0.06
        ax.add_patch(Rectangle((0, 0), b, h, facecolor=sombra, edgecolor="black", linewidth=1.8))
        if base_t is not None:
            etiqueta(b / 2, -sep, _txt(base_t, u), va="top")
        if alt_t is not None:
            etiqueta(-sep, h / 2, _txt(alt_t, u), ha="right")

    else:
        return False

    ax.set_aspect("equal")
    ax.axis("off")
    ax.margins(0.2)
    return True


def generar_figura_cnsc(datos_grafica: dict):
    if not datos_grafica or not isinstance(datos_grafica, dict):
        return None

    tipo = str(datos_grafica.get("tipo", "barras")).lower().strip()
    titulo = datos_grafica.get("titulo", "Análisis Gráfico - Prueba CNSC")
    eje_x = datos_grafica.get("eje_x", "")
    eje_y = datos_grafica.get("eje_y", "")
    series = datos_grafica.get("series", {})
    vertices = datos_grafica.get("vertices")

    es_histograma = "histogram" in tipo
    es_boxplot = any(k in tipo for k in ("boxplot", "caja", "bigote"))
    es_figura = any(k in tipo for k in ("figura", "sombread"))

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=130)

    try:
        # 0a. HISTOGRAMA
        if es_histograma:
            if not _dibujar_histograma(ax, datos_grafica):
                plt.close(fig)
                return None

        # 0b. DIAGRAMA DE CAJA Y BIGOTES
        elif es_boxplot:
            if not _dibujar_boxplot(ax, datos_grafica):
                plt.close(fig)
                return None

        # 0c. FIGURAS PLANAS CON ÁREAS SOMBREADAS
        elif es_figura:
            if not _dibujar_figura_plana(ax, datos_grafica):
                plt.close(fig)
                return None

        # 1. GEOMETRÍA / PLANO CARTESIANO / POLÍGONOS (Solo cuando es geométrico)
        elif vertices or any(k in tipo for k in ("poligono", "polígono", "geometria", "geometría", "cartesiano", "triangulo", "triángulo")):
            nombres, coords = [], []
            fuente_v = vertices or datos_grafica.get("puntos")
            if isinstance(fuente_v, dict):
                nombres = list(fuente_v.keys())
                coords = list(fuente_v.values())
            elif isinstance(fuente_v, list):
                letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                for i, p in enumerate(fuente_v):
                    if isinstance(p, dict):
                        nombres.append(p.get("nombre", letras[i % 26]))
                        coords.append([p.get("x", 0), p.get("y", 0)])
                    elif isinstance(p, (list, tuple)) and len(p) >= 2:
                        nombres.append(letras[i % 26])
                        coords.append([p[0], p[1]])

            if not coords:
                plt.close(fig)
                return None

            xs = [float(p[0]) for p in coords]
            ys = [float(p[1]) for p in coords]
            ax.plot(xs + [xs[0]], ys + [ys[0]], color="#1f77b4", linewidth=2.3, zorder=3)
            ax.fill(xs + [xs[0]], ys + [ys[0]], color="#1f77b4", alpha=0.15, zorder=2)
            ax.scatter(xs, ys, color="#d62728", s=70, zorder=4)

            for nombre, (px, py) in zip(nombres, coords):
                ax.annotate(f"{nombre}({px:g}, {py:g})", (px, py), textcoords="offset points", xytext=(6, 6), fontsize=9, fontweight="bold")

            ax.axhline(0, color="black", linewidth=0.9)
            ax.axvline(0, color="black", linewidth=0.9)
            ax.set_aspect("equal", adjustable="datalim")
            ax.margins(0.2)

        # 2. GRÁFICA CIRCULAR / TORTA
        elif any(k in tipo for k in ("torta", "circular", "pie", "sector")):
            x_vals, y_vals = _extraer_xy(datos_grafica)
            if not x_vals or not y_vals:
                plt.close(fig)
                return None
            y_num = [float(v) for v in y_vals]
            ax.pie(y_num, labels=[str(c) for c in x_vals], autopct="%1.1f%%", startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 1.2}, textprops={"fontsize": 9})
            ax.axis("equal")

        # 3. DISPERSIÓN
        elif any(k in tipo for k in ("dispersion", "dispersión", "scatter", "nube")):
            x_vals, y_vals = _extraer_xy(datos_grafica)
            if not x_vals or not y_vals:
                plt.close(fig)
                return None
            x_num = [float(v) for v in x_vals]
            y_num = [float(v) for v in y_vals]
            ax.scatter(x_num, y_num, color="#d62728", s=75, alpha=0.9, edgecolors="black", zorder=4)
            for px, py in zip(x_num, y_num):
                ax.annotate(f"({px:g}, {py:g})", (px, py), textcoords="offset points", xytext=(6, 5), fontsize=8.5, fontweight="bold")
            ax.margins(0.18)

        # 4. GRÁFICA DE LÍNEAS / SERIES TEMPORALES / FUNCIONES
        elif any(k in tipo for k in ("linea", "línea", "line", "temporal", "funcion", "función", "tendencia")):
            x_vals, y_vals = _extraer_xy(datos_grafica)
            if series and isinstance(series, dict):
                for nombre_serie, vals in series.items():
                    y_num = [float(v) for v in vals]
                    etiquetas_x = x_vals if len(x_vals) == len(y_num) else list(range(1, len(y_num) + 1))
                    ax.plot(etiquetas_x, y_num, marker="o", linewidth=2.2, label=nombre_serie)
                    for px, py in zip(etiquetas_x, y_num):
                        ax.annotate(f"{py:g}", (px, py), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.5, fontweight="bold")
                ax.legend(frameon=True)
            elif y_vals:
                y_num = [float(v) for v in y_vals]
                etiquetas_x = x_vals if len(x_vals) == len(y_num) else list(range(1, len(y_num) + 1))
                ax.plot(etiquetas_x, y_num, marker="o", color="#1f77b4", linewidth=2.3)
                for px, py in zip(etiquetas_x, y_num):
                    ax.annotate(f"{py:g}", (px, py), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.5, fontweight="bold")
            else:
                plt.close(fig)
                return None
            ax.margins(0.15)

        # 5. GRÁFICA DE BARRAS (Por defecto)
        else:
            x_vals, y_vals = _extraer_xy(datos_grafica)
            if not x_vals or not y_vals:
                plt.close(fig)
                return None
            y_num = [float(v) for v in y_vals]
            colores = ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#d62728"]
            bars = ax.bar([str(c) for c in x_vals], y_num, color=colores[:len(x_vals)], edgecolor="black", linewidth=0.7)
            for bar in bars:
                yval = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2.0, yval, f"{yval:g}", ha="center", va="bottom", fontsize=9, fontweight="bold")

        ax.set_title(titulo, fontsize=10.5, fontweight="bold", pad=12, wrap=True)
        if not (es_figura or any(k in tipo for k in ("torta", "circular", "pie", "sector"))):
            if eje_x:
                ax.set_xlabel(eje_x, fontsize=9, fontweight="bold")
            if eje_y:
                ax.set_ylabel(eje_y, fontsize=9, fontweight="bold")

        plt.tight_layout()
        return fig

    except Exception:
        plt.close(fig)
        return None