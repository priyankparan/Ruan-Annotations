import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def _setup_iv_ax(ax, xlim, ylim, xlabel="$V_D$", ylabel="$I_D$", title=None):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.plot(xlim[1], 0, ">", color="#111827", ms=6, clip_on=False)
    ax.plot(0, ylim[1], "^", color="#111827", ms=6, clip_on=False)
    ax.text(xlim[1], -0.06 * (ylim[1] - ylim[0]), xlabel, ha="right", va="top", fontweight="bold")
    ax.text(0.03 * (xlim[1] - xlim[0]), ylim[1], ylabel, ha="left", va="top", fontweight="bold")
    if title:
        ax.set_title(title, fontweight="bold", pad=10)


def draw_fig_1_1():
    """Figure 1.1: Diode circuit symbol alongside complete piecewise I-V characteristic."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [1, 1.4]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=3.0, fontsize=11)
        d += elm.Dot(open=True).label("Anode ($A$)", loc="left")
        d += (d1 := elm.Diode().right().label("$D$", loc="top"))
        d += elm.CurrentLabelInline(direction="in").at(d1).label("$I_D$", loc="top")
        d += elm.Dot(open=True).label("Cathode ($K$)", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Diode Circuit Symbol", fontweight="bold")
    ax1.axis("off")

    _setup_iv_ax(ax2, (-5.5, 3.0), (-4.0, 4.5), "$V_D$", "$I_D$", "(b) Complete $I\\text{-}V$ Characteristic")
    vf = np.linspace(0, 1.8, 200)
    ax2.plot(vf, np.clip(0.08 * (np.exp(2.3 * vf) - 1), 0, 4.2), color="#1565C0", lw=2.3)
    vr = np.linspace(-3.8, 0, 100)
    ax2.plot(vr, -0.18 * (1 - np.exp(vr * 3)), color="#1565C0", lw=2.3)
    vb = np.linspace(-4.15, -3.8, 60)
    ax2.plot(vb, np.clip(-0.18 - 11.0 * (-3.8 - vb), -3.8, 0), color="#C62828", lw=2.4)
    ax2.plot([0.7, 0.7], [0, 0.35], "--", color="#64748B", lw=1.0)
    ax2.text(0.7, -0.35, "$V_\\gamma$", ha="center", va="top", fontweight="bold")
    ax2.text(-3.8, 0.25, "$-V_{BR}$", ha="center", va="bottom", fontweight="bold", color="#C62828")
    ax2.text(-1.8, -0.45, "$\\approx -I_S$ (Reverse Leakage)", ha="center", va="top", fontsize=9, color="#1565C0")
    ax2.text(-4.3, -2.5, "Reverse\nBreakdown", ha="right", va="center", fontsize=9, fontweight="bold", color="#C62828")
    ax2.text(1.7, 3.2, "Forward-Bias\nRegion", ha="left", va="center", fontsize=9, fontweight="bold", color="#1565C0")

    fig.tight_layout()
    fig.savefig("assets/Figure-1.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_1_2():
    """Figure 1.2: Effect of temperature on PN junction I-V characteristic (T2 > T1)."""
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    fig.patch.set_facecolor("white")
    _setup_iv_ax(ax, (-4.5, 2.5), (-3.0, 4.5), "$V_D$", "$I_D$", "Effect of Temperature on PN Junction ($T_2 > T_1$)")
    vf1 = np.linspace(0, 1.6, 200)
    ax.plot(vf1, np.clip(0.05 * (np.exp(2.8 * vf1) - 1), 0, 4.2), color="#1565C0", lw=2.2, label="$T_1$ (Lower Temp)")
    ax.plot([-3.5, 0], [-0.25, -0.25], color="#1565C0", lw=2.2)
    vf2 = np.linspace(0, 1.4, 200)
    ax.plot(vf2, np.clip(0.14 * (np.exp(2.8 * vf2) - 1), 0, 4.2), "--", color="#C62828", lw=2.2, label="$T_2 > T_1$ (Higher Temp)")
    ax.plot([-3.5, 0], [-0.95, -0.95], "--", color="#C62828", lw=2.2)
    ax.annotate("", xy=(1.05, 2.5), xytext=(1.42, 2.5), arrowprops=dict(arrowstyle="->", color="#111827", lw=1.5))
    ax.text(1.48, 2.5, "$-2\\text{ mV}/^\\circ\\text{C}$\nleftward shift", va="center", fontsize=9)
    ax.annotate("", xy=(-2.0, -0.95), xytext=(-2.0, -0.25), arrowprops=dict(arrowstyle="->", color="#111827", lw=1.5))
    ax.text(-2.1, -1.4, "$I_S$ doubles every $\\approx 10^\\circ\\text{C}$", ha="center", va="top", fontsize=9, color="#C62828", fontweight="bold")
    ax.legend(loc="upper left", fontsize=9.5)
    fig.savefig("assets/Figure-1.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_1_3():
    """Figure 1.3: Static DC resistance RD vs dynamic AC resistance rd at Q-point."""
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    fig.patch.set_facecolor("white")
    _setup_iv_ax(ax, (-0.3, 2.2), (-0.4, 4.5), "$V_D$", "$I_D$", "Static ($R_D$) vs. Dynamic ($r_d$) Resistance at $Q$")
    v = np.linspace(0, 1.75, 250)
    i = 0.04 * (np.exp(2.6 * v) - 1)
    mask = i <= 4.3
    ax.plot(v[mask], i[mask], color="#1565C0", lw=2.4)
    vq = 1.25
    iq = 0.04 * (np.exp(2.6 * vq) - 1)
    slope_tan = 0.04 * 2.6 * np.exp(2.6 * vq)
    ax.plot([0, vq * 1.3], [0, iq * 1.3], "--", color="#2E7D32", lw=1.8, label="Secant: slope $= 1/R_D$")
    vt = np.linspace(vq - 0.55, vq + 0.45, 50)
    ax.plot(vt, iq + slope_tan * (vt - vq), "-.", color="#C62828", lw=1.9, label="Tangent: slope $= 1/r_d$")
    ax.plot(vq, iq, "o", color="#111827", ms=6)
    ax.plot([vq, vq], [0, iq], ":", color="#64748B")
    ax.plot([0, vq], [iq, iq], ":", color="#64748B")
    ax.text(vq, -0.18, "$V_{DQ}$", ha="center", va="top", fontweight="bold")
    ax.text(-0.06, iq, "$I_{DQ}$", ha="right", va="center", fontweight="bold")
    ax.text(vq + 0.07, iq - 0.15, "$Q(V_{DQ}, I_{DQ})$", fontweight="bold")
    ax.text(0.55, 0.85, "$R_D = V_{DQ}/I_{DQ}$", color="#2E7D32", fontweight="bold")
    ax.text(1.48, 2.65, "$r_d = dV_D/dI_D|_Q$", color="#C62828", fontweight="bold")
    ax.legend(loc="upper left", fontsize=9)
    fig.savefig("assets/Figure-1.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_1_4():
    """Figure 1.4: Comparison of the four diode circuit models and their I-V approximations."""
    fig, axes = plt.subplots(2, 4, figsize=(13, 6.2))
    fig.patch.set_facecolor("white")
    titles = ["(a) Ideal Diode", "(b) Constant Drop ($V_\\gamma$)", "(c) Piecewise-Linear", "(d) Small-Signal AC"]

    for k in range(4):
        _setup_iv_ax(axes[0, k], (-1.5, 2.2), (-0.5, 3.0), "$v_D$", "$i_D$", titles[k])
        if k == 0:
            axes[0, k].plot([-1.4, 0, 0], [0, 0, 2.7], color="#1565C0", lw=2.4)
            with schemdraw.Drawing(show=False) as d:
                d.config(unit=2.5, fontsize=10)
                d += elm.Dot(open=True).label("$A$", loc="left")
                d += elm.Diode().right().label("Ideal")
                d += elm.Dot(open=True).label("$K$", loc="right")
                d.draw(show=False, canvas=axes[1, k])
                axes[1, k].set_aspect("equal")
        elif k == 1:
            axes[0, k].plot([-1.4, 0.7, 0.7], [0, 0, 2.7], color="#1565C0", lw=2.4)
            axes[0, k].text(0.7, -0.25, "$V_\\gamma$", ha="center", va="top", fontweight="bold")
            with schemdraw.Drawing(show=False) as d:
                d.config(unit=2.2, fontsize=10)
                d += elm.Dot(open=True).label("$A$", loc="left")
                d += elm.Diode().right().label("Ideal")
                d += elm.SourceV().right().reverse().label("$V_\\gamma$")
                d += elm.Dot(open=True).label("$K$", loc="right")
                d.draw(show=False, canvas=axes[1, k])
                axes[1, k].set_aspect("equal")
        elif k == 2:
            axes[0, k].plot([-1.4, 0.7, 1.9], [0, 0, 2.7], color="#1565C0", lw=2.4)
            axes[0, k].text(0.7, -0.25, "$V_\\gamma$", ha="center", va="top", fontweight="bold")
            axes[0, k].text(1.4, 1.6, "slope$=1/r_{\\mathrm{avg}}$", fontsize=8.5, color="#C62828")
            with schemdraw.Drawing(show=False) as d:
                d.config(unit=2.0, fontsize=10)
                d += elm.Dot(open=True).label("$A$", loc="left")
                d += elm.Diode().right()
                d += elm.SourceV().right().reverse().label("$V_\\gamma$")
                d += elm.Resistor().right().label("$r_{\\mathrm{avg}}$")
                d += elm.Dot(open=True).label("$K$", loc="right")
                d.draw(show=False, canvas=axes[1, k])
                axes[1, k].set_aspect("equal")
        elif k == 3:
            v = np.linspace(0, 1.8, 100)
            axes[0, k].plot(v, np.clip(0.05 * (np.exp(2.4 * v) - 1), 0, 2.8), ":", color="#64748B", lw=1.2)
            axes[0, k].plot([0.7, 1.8], [0.2, 2.5], color="#C62828", lw=2.3)
            axes[0, k].plot(1.25, 1.35, "o", color="#111827", ms=5)
            axes[0, k].text(1.32, 1.25, "$Q$", fontweight="bold")
            with schemdraw.Drawing(show=False) as d:
                d.config(unit=2.5, fontsize=10)
                d += elm.Dot(open=True).label("$a$", loc="left")
                d += elm.Resistor().right().label("$r_d$")
                d += elm.Dot(open=True).label("$k$", loc="right")
                d.draw(show=False, canvas=axes[1, k])
                axes[1, k].set_aspect("equal")
        axes[1, k].axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-1.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_1_5():
    """Figure 1.5: Load-line construction for a diode in series with a Thevenin source."""
    from scipy.optimize import brentq
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2), gridspec_kw={"width_ratios": [1, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=3.0, fontsize=11)
        d += elm.SourceV().up().label("$V_{\\mathrm{Th}}$")
        d += elm.Resistor().right().label("$R_{\\mathrm{Th}}$")
        d += elm.Diode().down().label("$D$")
        d += elm.Line().left()
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Thévenin Diode Circuit", fontweight="bold")
    ax1.axis("off")

    _setup_iv_ax(ax2, (-0.3, 4.2), (-0.4, 4.2), "$V_D$", "$I_D$", "(b) DC Load-Line Construction")
    v = np.linspace(0, 1.8, 200)
    i = 0.05 * (np.exp(2.4 * v) - 1)
    ax2.plot(v[i <= 4.0], i[i <= 4.0], color="#1565C0", lw=2.4, label="Diode $I\\text{-}V$ Curve")
    vth, ith = 3.5, 3.2
    ax2.plot([0, vth], [ith, 0], color="#C62828", lw=2.2, label="DC Load Line")
    vq = brentq(lambda x: 0.05 * (np.exp(2.4 * x) - 1) - ith * (1 - x / vth), 0, 1.8)
    iq = ith * (1 - vq / vth)
    ax2.plot(vq, iq, "o", color="#111827", ms=6)
    ax2.plot([vq, vq], [0, iq], "--", color="#64748B", lw=1.1)
    ax2.plot([0, vq], [iq, iq], "--", color="#64748B", lw=1.1)
    ax2.text(vq, -0.22, "$V_{DQ}$", ha="center", va="top", fontweight="bold")
    ax2.text(-0.08, iq, "$I_{DQ}$", ha="right", va="center", fontweight="bold")
    ax2.text(vq + 0.12, iq + 0.18, "$Q(V_{DQ}, I_{DQ})$", fontweight="bold")
    ax2.text(vth, -0.22, "$V_{\\mathrm{Th}}$", ha="center", va="top", fontweight="bold", color="#C62828")
    ax2.text(-0.08, ith, "$V_{\\mathrm{Th}}/R_{\\mathrm{Th}}$", ha="right", va="center", fontweight="bold", color="#C62828")
    ax2.legend(loc="upper right", fontsize=9)

    fig.tight_layout()
    fig.savefig("assets/Figure-1.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_1_6():
    """Figure 1.6: Series-connected diodes with shunt RP and parallel diodes with ballast RB."""
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        # (a) Series diodes
        d += elm.Dot(open=True).label("$+$", loc="left")
        d.push()
        d += elm.Diode().down().label("$D_1$")
        d.push()
        d += elm.Line().right()
        d += elm.Resistor().up().label("$R_{P1}$", loc="bot")
        d += elm.Line().left()
        d.pop()
        d += elm.Diode().down().label("$D_2$")
        d.push()
        d += elm.Line().right()
        d += elm.Resistor().up().label("$R_{P2}$", loc="bot")
        d.pop()
        d += elm.Dot(open=True).label("$-$", loc="left")
        d.pop()

        # (b) Parallel diodes shifted right
        d.move(dx=6.0, dy=0)
        d += elm.Dot(open=True).label("$I_{\\mathrm{total}}$", loc="top")
        d += elm.Line().down().length(0.5)
        d.push()
        d += elm.Line().left().length(1.2)
        d += elm.Resistor().down().label("$R_{B1}$")
        d += elm.Diode().down().label("$D_1$")
        d += elm.Line().right().length(1.2)
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$R_{B2}$", loc="bot")
        d += elm.Diode().down().label("$D_2$", loc="bot")
        d += elm.Line().left().length(1.2)
        d += elm.Dot()
        d += elm.Line().down().length(0.5)
        d += elm.Dot(open=True).label("Out", loc="bot")
        d.save("assets/Figure-1.6.png", dpi=300)


def draw_fig_1_7():
    """Figure 1.7: Positive-logic two-input Diode OR and Diode AND gates."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=11)
        d += elm.Dot(open=True).label("$V_A$", loc="left")
        d += elm.Diode().right().label("$D_1$")
        d.push()
        d += elm.Dot()
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.Dot(open=True).label("$V_{\\mathrm{out}}$", loc="right")
        d.pop()
        d += elm.Resistor().down().label("$R$", loc="bot")
        d += elm.Ground()
        d.pop()
        d += elm.Line().down().length(1.8)
        d += elm.Diode().left().reverse().label("$D_2$", loc="bot")
        d += elm.Dot(open=True).label("$V_B$", loc="left")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Two-Input Diode OR Gate", fontweight="bold")
    ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=11)
        d += elm.Dot(open=True).label("$V_A$", loc="left")
        d += elm.Diode().right().reverse().label("$D_1$")
        d.push()
        d += elm.Dot()
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.Dot(open=True).label("$V_{\\mathrm{out}}$", loc="right")
        d.pop()
        d += elm.Resistor().up().label("$R$", loc="bot")
        d += elm.Vdd().label("$+V_{CC}$")
        d.pop()
        d += elm.Line().down().length(1.8)
        d += elm.Diode().left().label("$D_2$", loc="bot")
        d += elm.Dot(open=True).label("$V_B$", loc="left")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Two-Input Diode AND Gate", fontweight="bold")
    ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-1.7.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_1_8():
    """Figure 1.8: High-frequency diode small-signal model and Cj, Cd vs VD."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3), gridspec_kw={"width_ratios": [1, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.Resistor().down().label("$r_d$")
        d += elm.Line().left().length(1.0)
        d += elm.Dot(open=True).label("$K$", loc="left")
        d.pop()
        d += elm.Line().right().length(1.8)
        d.push()
        d += elm.Capacitor().down().label("$C_j$")
        d += elm.Line().left().length(1.8)
        d.pop()
        d += elm.Line().right().length(1.8)
        d += elm.Capacitor().down().label("$C_d$", loc="bot")
        d += elm.Line().left().length(1.8)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) High-Frequency Small-Signal Model", fontweight="bold")
    ax1.axis("off")

    ax2.set_xlim(-5, 1.0)
    ax2.set_ylim(0, 10)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle="--", alpha=0.4)
    vr = np.linspace(-5, 0.55, 200)
    vf = np.linspace(-0.2, 0.78, 200)
    ax2.plot(vr, 2.0 / np.sqrt(0.7 - vr), color="#1565C0", lw=2.3, label="$C_j$ (Junction)")
    ax2.plot(vf, np.clip(0.02 * np.exp(7.5 * vf), 0, 9.8), color="#C62828", lw=2.3, label="$C_d$ (Diffusion)")
    ax2.axvline(0, color="#111827", lw=1.0, ls="--")
    ax2.set_xlabel("$V_D$ (V)")
    ax2.set_ylabel("Capacitance (pF)")
    ax2.set_title("(b) $C_j$ and $C_d$ vs. Applied Voltage $V_D$", fontweight="bold")
    ax2.legend(loc="upper left", fontsize=9)

    fig.tight_layout()
    fig.savefig("assets/Figure-1.8.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_1_1()
    draw_fig_1_2()
    draw_fig_1_3()
    draw_fig_1_4()
    draw_fig_1_5()
    draw_fig_1_6()
    draw_fig_1_7()
    draw_fig_1_8()
    print("Chapter 1 figures generated.")
