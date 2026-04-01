import matplotlib
matplotlib.use("Agg")  # backend sem janela gráfica
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "chart.png")


def generate_chart() -> str:
    """Gera um gráfico de vendas mensais e salva como PNG. Retorna o caminho do arquivo."""

    meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
             "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
    vendas = [12000, 15400, 13200, 17800, 21000, 19500,
              22300, 24100, 20800, 26500, 28900, 31200]
    meta = [18000] * 12

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor("#1e1e2e")
    ax.set_facecolor("#1e1e2e")

    # Barras de vendas
    cores = ["#f38ba8" if v < m else "#a6e3a1" for v, m in zip(vendas, meta)]
    bars = ax.bar(meses, vendas, color=cores, zorder=2, width=0.6)

    # Linha de meta
    ax.plot(meses, meta, color="#cba6f7", linewidth=2,
            linestyle="--", marker="o", markersize=5, zorder=3, label="Meta")

    # Anotações nos topos das barras
    for bar, valor in zip(bars, vendas):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 300,
            f"R${valor/1000:.1f}k",
            ha="center", va="bottom",
            color="white", fontsize=7.5, fontweight="bold"
        )

    # Estilo dos eixos
    ax.tick_params(colors="white")
    ax.spines["bottom"].set_color("#585b70")
    ax.spines["left"].set_color("#585b70")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R${x/1000:.0f}k"))
    ax.set_ylim(0, max(vendas) * 1.15)
    ax.grid(axis="y", color="#45475a", linestyle="--", linewidth=0.7, zorder=0)

    # Labels
    ax.set_title("Vendas Mensais 2025", color="white", fontsize=14,
                 fontweight="bold", pad=12)
    ax.set_xlabel("Mês", color="#cdd6f4", fontsize=10)
    ax.set_ylabel("Receita (R$)", color="#cdd6f4", fontsize=10)

    # Legenda
    acima = mpatches.Patch(color="#a6e3a1", label="Acima da meta")
    abaixo = mpatches.Patch(color="#f38ba8", label="Abaixo da meta")
    meta_line = mpatches.Patch(color="#cba6f7", label="Meta mensal")
    ax.legend(handles=[acima, abaixo, meta_line],
              facecolor="#313244", labelcolor="white",
              edgecolor="#585b70", fontsize=9, loc="upper left")

    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close(fig)

    print(f"[chart] Gráfico salvo em: {OUTPUT_PATH}")
    return OUTPUT_PATH


if __name__ == "__main__":
    generate_chart()
    print("Gráfico gerado com sucesso!")
