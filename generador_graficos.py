import matplotlib.pyplot as plt
import numpy as np

def generar_figura_cnsc(datos_grafica: dict):
    if not datos_grafica or not isinstance(datos_grafica, dict):
        return None

    tipo = str(datos_grafica.get("tipo", "barras")).lower().strip()
    titulo = datos_grafica.get("titulo", "Análisis de Datos - Prueba CNSC")
    eje_x = datos_grafica.get("eje_x", "")
    eje_y = datos_grafica.get("eje_y", "")
    categorias = datos_grafica.get("categorias", [])
    valores = datos_grafica.get("valores", [])
    series = datos_grafica.get("series", {})

    if not categorias and not valores and not series:
        return None

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=130)

    try:
        if tipo in ("barras", "bar"):
            colores = ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd", "#d62728"]
            bars = ax.bar(categorias, valores, color=colores[:len(categorias)], edgecolor="black", linewidth=0.7)
            for bar in bars:
                yval = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2.0, yval, f"{yval:g}", ha="center", va="bottom", fontsize=9, fontweight="bold")

        elif tipo in ("lineas", "linea", "line"):
            if series and isinstance(series, dict):
                for nombre_serie, vals in series.items():
                    ax.plot(categorias, vals, marker="o", linewidth=2.2, label=nombre_serie)
                    for i, v in enumerate(vals):
                        if i < len(categorias):
                            ax.annotate(f"{v:g}", (categorias[i], v), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)
                ax.legend(frameon=True)
            else:
                ax.plot(categorias, valores, marker="o", color="#1f77b4", linewidth=2.2)
                for i, v in enumerate(valores):
                    ax.annotate(f"{v:g}", (categorias[i], v), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8)

        elif tipo in ("torta", "circular", "pie"):
            ax.pie(
                valores,
                labels=categorias,
                autopct="%1.1f%%",
                startangle=90,
                wedgeprops={"edgecolor": "white", "linewidth": 1.2},
                textprops={"fontsize": 9},
            )
            ax.axis("equal")

        elif tipo in ("dispersion", "scatter"):
            x_vals = datos_grafica.get("x", categorias)
            y_vals = datos_grafica.get("y", valores)
            ax.scatter(x_vals, y_vals, color="#d62728", s=65, alpha=0.85, edgecolors="black")

        else:
            ax.bar(categorias, valores, color="#1f77b4")

        ax.set_title(titulo, fontsize=11, fontweight="bold", pad=12)
        if tipo not in ("torta", "circular", "pie"):
            if eje_x:
                ax.set_xlabel(eje_x, fontsize=9.5, fontweight="bold")
            if eje_y:
                ax.set_ylabel(eje_y, fontsize=9.5, fontweight="bold")
            plt.xticks(rotation=15 if len(categorias) > 4 else 0, fontsize=8.5)
            plt.yticks(fontsize=8.5)

        plt.tight_layout()
        return fig

    except Exception:
        plt.close(fig)
        return None
