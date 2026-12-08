import matplotlib.pyplot as plt
import numpy as np

def generar_figura_cnsc(datos_grafica: dict):
    if not datos_grafica or not isinstance(datos_grafica, dict):
        return None

    tipo = str(datos_grafica.get("tipo", "barras")).lower().strip()
    titulo = datos_grafica.get("titulo", "Análisis Gráfico - Prueba CNSC")
    eje_x = datos_grafica.get("eje_x", "Eje X")
    eje_y = datos_grafica.get("eje_y", "Eje Y")
    categorias = datos_grafica.get("categorias", [])
    valores = datos_grafica.get("valores", [])
    series = datos_grafica.get("series", {})
    vertices = datos_grafica.get("vertices") or datos_grafica.get("puntos")

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=130)

    try:
        # 1. GEOMETRÍA / PLANO CARTESIANO / POLÍGONOS (acepta dict o lista)
        if vertices or tipo in ("poligono", "geometria", "cartesiano", "triangulo", "rectangulo"):
            nombres = []
            coords = []
            if isinstance(vertices, dict) and len(vertices) > 0:
                nombres = list(vertices.keys())
                coords = list(vertices.values())
            elif isinstance(vertices, list) and len(vertices) > 0:
                letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                for i, p in enumerate(vertices):
                    if isinstance(p, dict):
                        nombres.append(p.get("nombre", letras[i % 26]))
                        coords.append([p.get("x", 0), p.get("y", 0)])
                    elif isinstance(p, (list, tuple)) and len(p) >= 2:
                        nombres.append(letras[i % 26])
                        coords.append([p[0], p[1]])
            elif categorias and valores and len(categorias) == len(valores):
                letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                nombres = [letras[i % 26] for i in range(len(categorias))]
                coords = [[float(x), float(y)] for x, y in zip(categorias, valores)]

            if not coords:
                plt.close(fig)
                return None

            xs = [float(p[0]) for p in coords]
            ys = [float(p[1]) for p in coords]
            xs_cerrado = xs + [xs[0]]
            ys_cerrado = ys + [ys[0]]

            ax.plot(xs_cerrado, ys_cerrado, color="#1f77b4", linewidth=2.3, zorder=3)
            ax.fill(xs_cerrado, ys_cerrado, color="#1f77b4", alpha=0.15, zorder=2)
            ax.scatter(xs, ys, color="#d62728", s=70, zorder=4)

            for nombre, (px, py) in zip(nombres, coords):
                ax.annotate(
                    f"{nombre}({px:g}, {py:g})",
                    (px, py),
                    textcoords="offset points",
                    xytext=(6, 6),
                    fontsize=9,
                    fontweight="bold",
                    color="#111111",
                )

            ax.axhline(0, color="black", linewidth=0.9)
            ax.axvline(0, color="black", linewidth=0.9)
            ax.set_aspect("equal", adjustable="datalim")
            ax.margins(0.2)

        # 2. GRÁFICA DE BARRAS
        elif tipo in ("barras", "bar") and categorias and valores:
            colores = ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#d62728"]
            bars = ax.bar(categorias, valores, color=colores[:len(categorias)], edgecolor="black", linewidth=0.7)
            for bar in bars:
                yval = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2.0, yval, f"{yval:g}", ha="center", va="bottom", fontsize=9, fontweight="bold")

               # 3. GRÁFICA DE LÍNEAS / FUNCIONES / SERIES TEMPORALES
        elif any(p in tipo for p in ("linea", "línea", "line", "temporal", "funcion", "función")):
            x_cat = categorias or datos_grafica.get("x") or datos_grafica.get("tiempos") or []
            y_val = valores or datos_grafica.get("y") or []

            if series and isinstance(series, dict):
                for nombre_serie, vals in series.items():
                    etiquetas_x = x_cat if len(x_cat) == len(vals) else list(range(1, len(vals) + 1))
                    ax.plot(etiquetas_x, vals, marker="o", linewidth=2.2, label=nombre_serie)
                    for px, py in zip(etiquetas_x, vals):
                        ax.annotate(f"{py:g}", (px, py), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.5, fontweight="bold")
                ax.legend(frameon=True)
            elif y_val:
                etiquetas_x = x_cat if len(x_cat) == len(y_val) else list(range(1, len(y_val) + 1))
                ax.plot(etiquetas_x, y_val, marker="o", color="#1f77b4", linewidth=2.3)
                for px, py in zip(etiquetas_x, y_val):
                    ax.annotate(f"{py:g}", (px, py), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.5, fontweight="bold")
            else:
                plt.close(fig)
                return None
            ax.margins(0.15)


        # 4. GRÁFICA CIRCULAR / TORTA
        elif tipo in ("torta", "circular", "pie") and categorias and valores:
            ax.pie(
                valores,
                labels=categorias,
                autopct="%1.1f%%",
                startangle=90,
                wedgeprops={"edgecolor": "white", "linewidth": 1.2},
                textprops={"fontsize": 9},
            )
            ax.axis("equal")

               # 5. DISPERSIÓN (acepta x/y, categorias/valores, o lista de pares ordenados)
        elif tipo in ("dispersion", "scatter"):
            x_vals = datos_grafica.get("x") or datos_grafica.get("valores_x") or categorias
            y_vals = datos_grafica.get("y") or datos_grafica.get("valores_y") or valores
            puntos_extra = datos_grafica.get("puntos_clave") or datos_grafica.get("datos") or datos_grafica.get("pares")

            if (not x_vals or not y_vals) and isinstance(puntos_extra, list):
                x_vals, y_vals = [], []
                for p in puntos_extra:
                    if isinstance(p, (list, tuple)) and len(p) >= 2:
                        x_vals.append(float(p[0]))
                        y_vals.append(float(p[1]))
                    elif isinstance(p, dict):
                        x_vals.append(float(p.get("x", 0)))
                        y_vals.append(float(p.get("y", 0)))

            if not x_vals or not y_vals:
                plt.close(fig)
                return None

            x_num = [float(v) for v in x_vals]
            y_num = [float(v) for v in y_vals]
            ax.scatter(x_num, y_num, color="#d62728", s=75, alpha=0.9, edgecolors="black", zorder=4)
            for px, py in zip(x_num, y_num):
                ax.annotate(f"({px:g}, {py:g})", (px, py), textcoords="offset points", xytext=(6, 5), fontsize=8.5, fontweight="bold")
            ax.margins(0.18)

        else:
            plt.close(fig)
            return None

        ax.set_title(titulo, fontsize=10.5, fontweight="bold", pad=12, wrap=True)
        if tipo not in ("torta", "circular", "pie"):
            if eje_x:
                ax.set_xlabel(eje_x, fontsize=9, fontweight="bold")
            if eje_y:
                ax.set_ylabel(eje_y, fontsize=9, fontweight="bold")

        plt.tight_layout()
        return fig

    except Exception:
        plt.close(fig)
        return None
