import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_2_1():
    """Figure 2.1: Schottky diode symbol, metal-semiconductor structure, and forward I-V comparison."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.5, 3.8), gridspec_kw={"width_ratios": [0.9, 1.1, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.Schottky().right().label("Schottky")
        d += elm.Dot(open=True).label("$K$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Schottky Symbol", fontweight="bold")
    ax1.axis("off")

    ax2.set_xlim(0, 6); ax2.set_ylim(0, 4); ax2.axis("off")
    ax2.add_patch(patches.Rectangle((0.8, 1.2), 1.8, 1.6, facecolor="#CBD5E1", edgecolor="#111827", lw=1.5))
    ax2.add_patch(patches.Rectangle((2.6, 1.2), 2.6, 1.6, facecolor="#E3F2FD", edgecolor="#111827", lw=1.5))
    ax2.text(1.7, 2.0, "Metal\n(Al/Pt)", ha="center", va="center", fontweight="bold")
    ax2.text(3.9, 2.0, "$n$-type\nSemiconductor", ha="center", va="center", fontweight="bold")
    ax2.plot([0.2, 0.8], [2.0, 2.0], color="#111827", lw=1.6)
    ax2.plot([5.2, 5.8], [2.0, 2.0], color="#111827", lw=1.6)
    ax2.set_title("(b) Metal–Semiconductor Junction", fontweight="bold")

    ax3.set_xlim(0, 1.0); ax3.set_ylim(0, 10)
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False)
    ax3.grid(True, linestyle="--", alpha=0.4)
    v = np.linspace(0, 0.95, 200)
    ax3.plot(v, np.clip(0.05 * (np.exp(14 * (v - 0.15)) - 1), 0, 9.8), color="#2E7D32", lw=2.3, label="Schottky ($0.15\\text{–}0.45\\text{ V}$)")
    ax3.plot(v, np.clip(0.05 * (np.exp(14 * (v - 0.55)) - 1), 0, 9.8), color="#1565C0", lw=2.3, label="Silicon PN ($\\approx 0.7\\text{ V}$)")
    ax3.set_xlabel("$V_D$ (V)"); ax3.set_ylabel("$I_D$ (mA)")
    ax3.set_title("(c) Forward $I\\text{-}V$ Comparison", fontweight="bold")
    ax3.legend(loc="upper left", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-2.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_2_2():
    """Figure 2.2: LED symbol, radiative recombination across direct bandgap, and drive circuit."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.5, 4.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.LED().right().label("LED", loc="bot")
        d += elm.Dot(open=True).label("$K$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) LED Symbol", fontweight="bold")
    ax1.axis("off")

    ax2.set_xlim(0, 6); ax2.set_ylim(0, 4.5); ax2.axis("off")
    ax2.plot([0.8, 5.2], [3.4, 3.4], color="#1565C0", lw=2.2)
    ax2.plot([0.8, 5.2], [1.2, 1.2], color="#C62828", lw=2.2)
    ax2.text(0.8, 3.6, "$E_C$ (Conduction Band)", fontsize=9, fontweight="bold", color="#1565C0")
    ax2.text(0.8, 0.7, "$E_V$ (Valence Band)", fontsize=9, fontweight="bold", color="#C62828")
    ax2.annotate("", xy=(2.6, 1.4), xytext=(2.6, 3.2), arrowprops=dict(arrowstyle="->", color="#111827", lw=1.8))
    ax2.annotate("", xy=(4.6, 2.3), xytext=(2.8, 2.3), arrowprops=dict(arrowstyle="->", color="#EF6C00", lw=2.0))
    ax2.text(3.7, 2.55, "$h\\nu \\approx E_g$", color="#EF6C00", fontweight="bold", ha="center")
    ax2.set_title("(b) Direct Bandgap Recombination", fontweight="bold")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.SourceV().up().label("$V_{CC}$")
        d += elm.Resistor().right().label("$R_S$")
        d += elm.LED().down().label("LED")
        d += elm.Line().left()
        d += elm.Ground()
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Current-Limiting Drive Circuit", fontweight="bold")
    ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-2.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_2_3():
    """Figure 2.3: Photodiode symbol, illuminated I-V family, and transimpedance readout."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [0.8, 1.3, 1.2]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.Photodiode().right().label("$D_P$", loc="bot")
        d += elm.Dot(open=True).label("$K$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Photodiode Symbol", fontweight="bold")
    ax1.axis("off")

    ax2.set_xlim(-4.0, 1.8); ax2.set_ylim(-4.2, 2.2)
    ax2.spines["left"].set_position("zero"); ax2.spines["bottom"].set_position("zero")
    ax2.spines["right"].set_visible(False); ax2.spines["top"].set_visible(False)
    v = np.linspace(-3.8, 1.0, 200)
    for il, col, lbl in [(0.0, "#111827", "$P_{\\mathrm{opt}}=0$"), (0.9, "#1565C0", "$P_1$"),
                         (1.8, "#2E7D32", "$P_2$"), (2.8, "#C62828", "$P_3$")]:
        ax2.plot(v, np.clip(0.04 * (np.exp(4.0 * v) - 1) - il, -4.0, 2.0), color=col, lw=2.0, label=lbl)
    ax2.text(-2.2, -3.7, "Q-III: Photoconductive", fontsize=8.5, fontweight="bold", color="#1565C0", ha="center")
    ax2.text(0.85, -3.7, "Q-IV:\nPhotovoltaic", fontsize=8.5, fontweight="bold", color="#2E7D32", ha="center")
    ax2.set_title("(b) Illuminated $I\\text{-}V$ Curves", fontweight="bold")
    ax2.legend(loc="upper left", fontsize=8)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.6)
        d += elm.Ground()
        d += elm.Line().left().at(oa.in1).length(1.0)
        d.push()
        d += elm.Dot()
        d += elm.Photodiode().down().reverse().label("$D_P$")
        d += elm.Dot(open=True).label("$-V_R$", loc="bot")
        d.pop()
        d += elm.Line().up().length(1.4)
        d += elm.Resistor().right().tox(oa.out).label("$R_F$")
        d += elm.Line().down().toy(oa.out)
        d += elm.Dot()
        d += elm.Line().right().length(0.7)
        d += elm.Dot(open=True).label("$V_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Transimpedance Readout", fontweight="bold")
    ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-2.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_2_4():
    """Figure 2.4: Solar cell fourth-quadrant power-delivery curve and fill factor."""
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 0.85); ax.set_ylim(0, 1.2)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(True, linestyle="--", alpha=0.4)
    v = np.linspace(0, 0.72, 200)
    il = np.clip(1.0 - 1e-6 * (np.exp(v / 0.052) - 1), 0, 1.1)
    ax.plot(v, il, color="#1565C0", lw=2.5, label="$I_L(V)$")
    idx = np.argmax(v * il)
    vmp, imp = v[idx], il[idx]
    ax.add_patch(patches.Rectangle((0, 0), 0.72, 1.0, facecolor="none", edgecolor="#64748B", ls="--", lw=1.4, label="$V_{OC} \\times I_{SC}$"))
    ax.add_patch(patches.Rectangle((0, 0), vmp, imp, facecolor="#E8F5E9", edgecolor="#2E7D32", lw=1.8, alpha=0.7, label="$P_{\\max} = V_{mp} I_{mp}$"))
    ax.plot(vmp, imp, "o", color="#C62828", ms=6)
    ax.text(vmp + 0.02, imp + 0.03, "MPP $(V_{mp}, I_{mp})$", fontweight="bold", color="#C62828")
    ax.text(0.02, 1.03, "$I_{SC}$", fontweight="bold")
    ax.text(0.72, 0.04, "$V_{OC}$", fontweight="bold")
    ax.text(vmp * 0.5, imp * 0.5, "$\\mathrm{FF} = \\frac{V_{mp} I_{mp}}{V_{OC} I_{SC}}$", ha="center", va="center", fontsize=11, fontweight="bold", color="#2E7D32")
    ax.set_xlabel("Terminal Voltage $V$ (V)"); ax.set_ylabel("Load Current $I_L = -I_D$ (A)")
    ax.set_title("Solar Cell Power-Delivery Curve & Fill Factor", fontweight="bold")
    ax.legend(loc="upper right", fontsize=9)
    fig.savefig("assets/Figure-2.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_2_5():
    """Figure 2.5: Varactor diode symbol, Cj(VR) curve, and LC tank tuning circuit."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.5, 4.0), gridspec_kw={"width_ratios": [0.8, 1.3, 1.1]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.Varactor().right().label("Varactor", loc="bot")
        d += elm.Dot(open=True).label("$K$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Varactor Symbol", fontweight="bold"); ax1.axis("off")

    ax2.set_xlim(0, 12); ax2.set_ylim(0, 105)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle="--", alpha=0.4)
    vr = np.linspace(0, 12, 200)
    ax2.plot(vr, 100 / np.sqrt(1 + vr / 0.7), color="#1565C0", lw=2.3, label="Abrupt ($m=1/2$)")
    ax2.plot(vr, 100 / ((1 + vr / 0.7) ** 1.5), "--", color="#C62828", lw=2.3, label="Hyperabrupt ($m>1$)")
    ax2.set_xlabel("Reverse Voltage $V_R$ (V)"); ax2.set_ylabel("$C_j(V_R)$ (pF)")
    ax2.set_title("(b) $C_j$ vs. Reverse Bias $V_R$", fontweight="bold")
    ax2.legend(loc="upper right", fontsize=8.5)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=10)
        d += elm.Inductor().down().label("$L$")
        d += elm.Ground()
        d += elm.Line().right().length(1.8)
        d += elm.Varactor().up().label("$D_V$", loc="bot")
        d.push()
        d += elm.Dot()
        d += elm.Resistor().right().label("$R_B$")
        d += elm.Dot(open=True).label("$+V_R$", loc="right")
        d.pop()
        d += elm.Capacitor().up().label("$C_c$", loc="bot")
        d += elm.Line().left().length(1.8)
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) LC Tank Tuning Circuit", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-2.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_2_6():
    """Figure 2.6: Tunnel diode symbol, N-shaped I-V curve, and HF equivalent circuit."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.5, 4.0), gridspec_kw={"width_ratios": [0.8, 1.3, 1.1]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.Tunnel().right().label("Tunnel", loc="bot")
        d += elm.Dot(open=True).label("$K$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Tunnel Diode Symbol", fontweight="bold"); ax1.axis("off")

    ax2.set_xlim(-0.05, 0.6); ax2.set_ylim(-0.3, 6.0)
    ax2.spines["left"].set_position("zero"); ax2.spines["bottom"].set_position("zero")
    ax2.spines["right"].set_visible(False); ax2.spines["top"].set_visible(False)
    v = np.linspace(0, 0.58, 300)
    i = 5.0 * (v / 0.08) * np.exp(1 - v / 0.08) + 0.02 * (np.exp(9.5 * v) - 1)
    ax2.plot(v, np.clip(i, 0, 5.8), color="#1565C0", lw=2.3)
    ax2.axvspan(0.08, 0.34, color="#FFEBEE", alpha=0.6)
    ax2.text(0.09, 5.15, "$(V_P, I_P)$", fontweight="bold", color="#C62828")
    ax2.text(0.34, 0.35, "$(V_V, I_V)$", fontweight="bold", color="#2E7D32", ha="center")
    ax2.text(0.21, 3.6, "Negative\nResistance\n($-R_n$)", ha="center", fontsize=8.5, fontweight="bold", color="#C62828")
    ax2.set_title("(b) $N$-Shaped $I\\text{-}V$ Characteristic", fontweight="bold")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True)
        d += elm.Resistor().right().label("$R_s$")
        d += elm.Inductor().right().label("$L_s$")
        d.push()
        d += elm.Resistor().down().label("$-R_n$")
        d += elm.Line().left().length(4.4)
        d += elm.Dot(open=True)
        d.pop()
        d += elm.Line().right().length(1.5)
        d += elm.Capacitor().down().label("$C_j$", loc="bot")
        d += elm.Line().left().length(1.5)
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) HF Equivalent Circuit", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-2.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_2_7():
    """Figure 2.7: PIN diode P-I-N cross-section and RF resistance Rs vs IF."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))
    fig.patch.set_facecolor("white")

    ax1.set_xlim(0, 7); ax1.set_ylim(0, 4.5); ax1.axis("off")
    ax1.add_patch(patches.Rectangle((1.0, 1.4), 1.2, 1.7, facecolor="#FFEBEE", edgecolor="#111827", lw=1.5))
    ax1.add_patch(patches.Rectangle((2.2, 1.4), 2.6, 1.7, facecolor="#F1F5F9", edgecolor="#111827", lw=1.5))
    ax1.add_patch(patches.Rectangle((4.8, 1.4), 1.2, 1.7, facecolor="#E3F2FD", edgecolor="#111827", lw=1.5))
    ax1.text(1.6, 2.25, "$P^+$", ha="center", va="center", fontsize=11, fontweight="bold", color="#C62828")
    ax1.text(3.5, 2.25, "Intrinsic\n($I$-layer)", ha="center", va="center", fontsize=10, fontweight="bold")
    ax1.text(5.4, 2.25, "$N^+$", ha="center", va="center", fontsize=11, fontweight="bold", color="#1565C0")
    ax1.plot([0.3, 1.0], [2.25, 2.25], color="#111827", lw=1.6)
    ax1.plot([6.0, 6.7], [2.25, 2.25], color="#111827", lw=1.6)
    ax1.set_title("(a) PIN Diode $P\\text{-}I\\text{-}N$ Cross-Section", fontweight="bold")

    ax2.set_xlim(0.01, 100); ax2.set_ylim(0.5, 1000)
    ax2.set_xscale("log"); ax2.set_yscale("log")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle="--", alpha=0.4)
    i_f = np.logspace(-2, 2, 200)
    ax2.plot(i_f, 10.0 / (i_f ** 0.87), color="#1565C0", lw=2.4)
    ax2.set_xlabel("DC Forward Bias Current $I_F$ (mA)"); ax2.set_ylabel("RF Series Resistance $R_s$ ($\\Omega$)")
    ax2.set_title("(b) RF Resistance $R_s$ vs. Forward Current $I_F$", fontweight="bold")

    fig.tight_layout()
    fig.savefig("assets/Figure-2.7.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_2_1()
    draw_fig_2_2()
    draw_fig_2_3()
    draw_fig_2_4()
    draw_fig_2_5()
    draw_fig_2_6()
    draw_fig_2_7()
    print("Chapter 2 figures generated.")
