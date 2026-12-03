import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_7_1():
    """Figure 7.1: Zener symbol, complete I-V characteristic, and piecewise-linear breakdown model."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [0.85, 1.35, 1.0]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += elm.Dot(open=True).label("$A$", loc="left")
        d += elm.Zener().right().label("Zener", loc="bot")
        d += elm.Dot(open=True).label("$K$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Zener Diode Symbol", fontweight="bold"); ax1.axis("off")

    ax2.set_xlim(-4.5, 2.0); ax2.set_ylim(-4.5, 2.5)
    ax2.spines["left"].set_position("zero"); ax2.spines["bottom"].set_position("zero")
    ax2.spines["right"].set_visible(False); ax2.spines["top"].set_visible(False)
    vf = np.linspace(0, 1.2, 100)
    ax2.plot(vf, np.clip(0.05 * (np.exp(3.8 * vf) - 1), 0, 2.3), color="#1565C0", lw=2.2)
    ax2.plot([-3.0, 0], [-0.05, -0.05], color="#1565C0", lw=2.2)
    vb = np.linspace(-3.55, -3.0, 80)
    ax2.plot(vb, np.clip(-0.05 - 8.0 * (-3.0 - vb), -4.3, 0), color="#C62828", lw=2.4)
    ax2.text(-3.0, 0.25, "$-V_Z$", ha="center", fontweight="bold", color="#C62828")
    ax2.plot(-3.08, -0.65, "o", color="#111827", ms=5); ax2.text(-2.85, -0.65, "$I_{ZK}$", fontweight="bold")
    ax2.plot(-3.45, -3.65, "o", color="#111827", ms=5); ax2.text(-3.3, -3.65, "$I_{ZM}$", fontweight="bold")
    ax2.set_title("(b) Zener $I\\text{-}V$ Characteristic", fontweight="bold")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$K$ ($+$)", loc="top")
        d += elm.Resistor().down().label("$r_z$", loc="bot")
        d += elm.SourceV().down().reverse().label("$V_{Z0}$", loc="bot")
        d += elm.Dot(open=True).label("$A$ ($-$)", loc="bot")
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Breakdown Model", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-7.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_7_2():
    """Figure 7.2: Shunt Zener voltage regulator and small-signal AC equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.SourceV().up().label("$V_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R_S$")
        d.push()
        d += elm.Dot()
        d += elm.Zener().down().reverse().label("$D_Z$")
        d += elm.Dot()
        d += elm.Ground()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().length(1.2)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Shunt Zener Voltage Regulator", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.SourceSin().up().label("$\\Delta V_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R_S$")
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$r_z$")
        d += elm.Dot()
        d += elm.Ground()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().length(1.2)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Small-Signal AC Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-7.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_7_3():
    """Figure 7.3: Zener temperature coefficient vs nominal breakdown voltage VZ."""
    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    fig.patch.set_facecolor("white")
    vz = np.linspace(2.4, 11.5, 200)
    tc = -2.8 + 1.05 * (vz - 2.4) ** 0.95
    ax.plot(vz, tc, color="#1565C0", lw=2.5)
    ax.axhline(0, color="#111827", lw=1.2)
    ax.axvspan(5.0, 5.7, color="#E8F5E9", alpha=0.7)
    ax.text(5.35, 1.5, "Zero-TC\n($5.1\\text{–}5.6\\text{ V}$)", ha="center", fontweight="bold", color="#2E7D32")
    ax.set_xlabel("Nominal Breakdown Voltage $V_Z$ (V)")
    ax.set_ylabel("Temperature Coefficient ($\\mathrm{mV}/^\\circ\\mathrm{C}$)")
    ax.set_title("Zener Temperature Coefficient vs. Breakdown Voltage", fontweight="bold")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    fig.savefig("assets/Figure-7.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_7_4():
    """Figure 7.4: Unidirectional IC overvoltage clamp and bidirectional back-to-back TVS."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.Dot(open=True).label("$V_{\\mathrm{in}}$", loc="left")
        d += elm.Resistor().right().label("$R$")
        d.push()
        d += elm.Dot()
        d += elm.Zener().down().reverse().label("$D_Z$")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Opamp().anchor("in2")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Unidirectional IC Overvoltage Clamp", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("Line $+$", loc="left")
        d += elm.Resistor().right().label("$R_S$")
        d.push()
        d += elm.Dot()
        d += elm.Zener().down().label("$Z_1$", loc="bot")
        d += elm.Zener().down().reverse().label("$Z_2$", loc="bot")
        d += elm.Dot()
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("Load", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Bidirectional Back-to-Back TVS", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-7.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_7_1()
    draw_fig_7_2()
    draw_fig_7_3()
    draw_fig_7_4()
    print("Chapter 7 figures generated.")
