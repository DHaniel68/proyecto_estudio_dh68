import matplotlib.pyplot as plt
import numpy as np


def generar_figura_cnsc(spec: dict):
    """
    Genera una figura matplotlib limpia y legible para móvil/PC según
    la especificación estructurada entregada por la IA (estándar CNSC/ICFES/MEN).
    """
    if not spec or not isinstance(spec, dict):
        return None

    tipo = str(spec.get("tipo", "")).lower().strip()
    titulo = spec.get("titulo", "Análisis Gráfico")
    eje_x = spec.get("eje_x", "Eje X")
    eje_y = spec.get("eje_y", "Eje Y")

    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
    })

    fig, ax = plt.subplots(figsize=(6.2, 4.0), dpi=130)
    ax.grid(True, linestyle="--", alpha=0.45, color="#888888")
    ax.set_title(titulo, pad=12, color="#1B365D")
    ax.set_xlabel(eje_x)
    ax.set_ylabel(eje_y)

    try:
        # 1. ESTADÍSTICA: Diagrama de barras (simple o agrupado)
        if tipo == "barras":
            categorias = spec.get("categorias", [])
            valores = spec.get("valores", [])
            colores = ["#1B365D", "#2E86AB", "#F18F01", "#C73E1D", "#3B7A57", "#6A4C93"]
            barras = ax.bar(
                categorias,
                valores,
                color=[colores[i % len(colores)] for i in range(len(categorias))],
                edgecolor="black",
                width=0.55,
            )
            ax.set_ylim(0, max(valores) * 1.22 if valores else 10)
            for barra in barras:
                altura = barra.get_height()
                ax.annotate(
                    f"{altura:g}",
                    xy=(barra.get_x() + barra.get_width() / 2, altura),
                    xytext=(0, 4),
                    textcoords="offset points",
                    ha="center",
                    va="bottom",
                    fontweight="bold",
                )

        # 2. ESTADÍSTICA: Gráfico circular (torta con porcentajes)
        elif tipo == "torta":
            ax.clear()
            categorias = spec.get("categorias", [])
            valores = spec.get("valores", [])
            colores = ["#1B365D", "#2E86AB", "#F18F01", "#3B7A57", "#C73E1D", "#6A4C93"]
            ax.pie(
                valores,
                labels=categorias,
                autopct="%1.1f%%",
                startangle=90,
                colors=colores[: len(categorias)],
                wedgeprops={"edgecolor": "white", "linewidth": 1.5},
                textprops={"fontsize": 9.5, "fontweight": "bold"},
            )
            ax.set_title(titulo, pad=10, color="#1B365D", fontweight="bold")

        # 3. ESTADÍSTICA: Diagrama de caja y bigotes (Boxplot)
        elif tipo == "boxplot":
            grupos = spec.get("grupos", {})
            etiquetas = list(grupos.keys())
            datos = list(grupos.values())
            bp = ax.boxplot(datos, labels=etiquetas, patch_artist=True, widths=0.45)
            for patch in bp["boxes"]:
                patch.set_facecolor("#2E86AB")
                patch.set_alpha(0.75)
            for median in bp["medians"]:
                median.set_color("#C73E1D")
                median.set_linewidth(2)

        # 4. ÁLGEBRA Y TRIGONOMETRÍA: Funciones en el plano cartesiano
        elif tipo == "funcion":
            expresion = str(spec.get("expresion", "x"))
            x_min = float(spec.get("x_min", -5))
            x_max = float(spec.get("x_max", 5))
            x = np.linspace(x_min, x_max, 400)

            entorno_seguro = {
                "x": x,
                "np": np,
                "sin": np.sin,
                "cos": np.cos,
                "tan": np.tan,
                "sqrt": np.sqrt,
                "exp": np.exp,
                "log": np.log,
                "abs": np.abs,
                "pi": np.pi,
            }
            y = eval(expresion, {"__builtins__": {}}, entorno_seguro)
            if "tan" in expresion:
                y = np.where(np.abs(y) > 15, np.nan, y)

            ax.axhline(0, color="black", linewidth=1.1)
            ax.axvline(0, color="black", linewidth=1.1)
            ax.plot(x, y, color="#C73E1D", linewidth=2.3, label=f"f(x) = {expresion}")

            # Puntos clave destacados (vértice, cortes, máximos)
            puntos = spec.get("puntos_clave", [])
            for pt in puntos:
                px, py = float(pt[0]), float(pt[1])
                etiqueta = pt[2] if len(pt) > 2 else f"({px:g}, {py:g})"
                ax.scatter([px], [py], color="#1B365D", zorder=5, s=45)
                ax.annotate(
                    etiqueta,
                    (px, py),
                    textcoords="offset points",
                    xytext=(6, 6),
                    fontsize=8.5,
                    fontweight="bold",
                    color="#1B365D",
                )
            ax.legend(loc="best", frameon=True)

        # 5. GEOMETRÍA / TRIGONOMETRÍA: Polígono o Triángulo acotado
        elif tipo == "geometria":
            vertices = spec.get("vertices", [[0, 0], [4, 0], [0, 3]])
            xs = [v[0] for v in vertices] + [vertices[0][0]]
            ys = [v[1] for v in vertices] + [vertices[0][1]]
            ax.fill(xs, ys, color="#2E86AB", alpha=0.22)
            ax.plot(xs, ys, color="#1B365D", linewidth=2.2, marker="o")
            for idx, v in enumerate(vertices):
                nombre = v[2] if len(v) > 2 else f"P{idx+1}({v[0]},{v[1]})"
                ax.annotate(nombre, (v[0], v[1]), textcoords="offset points", xytext=(5, 5), fontweight="bold")
            ax.set_aspect("equal", adjustable="datalim")

        # 6. PROBABILIDAD / ESTADÍSTICA: Dispersión o serie temporal
        elif tipo == "linea":
            xs = spec.get("x_valores", [])
            ys = spec.get("y_valores", [])
            ax.plot(xs, ys, marker="o", color="#1B365D", linewidth=2.2, markersize=6)
            for xi, yi in zip(xs, ys):
                ax.annotate(f"{yi:g}", (xi, yi), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.5)

        plt.tight_layout()
        return fig

    except Exception:
        plt.close(fig)
        return None
