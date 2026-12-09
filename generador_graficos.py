import matplotlib.pyplot as plt
import numpy as np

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


def generar_figura_cnsc(datos_grafica: dict):
    if not datos_grafica or not isinstance(datos_grafica, dict):
        return None

    tipo = str(datos_grafica.get("tipo", "barras")).lower().strip()
    titulo = datos_grafica.get("titulo", "Análisis Gráfico - Prueba CNSC")
    eje_x = datos_grafica.get("eje_x", "")
    eje_y = datos_grafica.get("eje_y", "")
    series = datos_grafica.get("series", {})
    vertices = datos_grafica.get("vertices")

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=130)

    try:
        # 1. GEOMETRÍA / PLANO CARTESIANO / POLÍGONOS (Solo cuando es geométrico)
        if vertices or any(k in tipo for k in ("poligono", "polígono", "geometria", "geometría", "cartesiano", "triangulo", "triángulo")):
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
        if not any(k in tipo for k in ("torta", "circular", "pie", "sector")):
            if eje_x:
                ax.set_xlabel(eje_x, fontsize=9, fontweight="bold")
            if eje_y:
                ax.set_ylabel(eje_y, fontsize=9, fontweight="bold")

        plt.tight_layout()
        return fig

    except Exception:
        plt.close(fig)
        return None
