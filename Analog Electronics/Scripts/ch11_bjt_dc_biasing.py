import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_11_1():
    """Figure 11.1: Fixed-bias and emitter-stabilized BJT DC bias topologies."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d.push()
        d += elm.Vdd().label("$+V_{CC}$")
        d.pop()
        d += elm.Line().left().length(2.2)
        d += elm.Resistor().down().toy(q.base).label("$R_B$")
        d += elm.Dot()
        d.push()
        d += elm.Line().right().tox(q.base)
        d.pop()
        d += elm.Capacitor().left().label("$C_1$")
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Ground().at(q.emitter)
        d += elm.Capacitor().right().at(q.collector).label("$C_2$")
        d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Fixed-Bias (Base-Bias) Circuit", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d.push()
        d += elm.Vdd().label("$+V_{CC}$")
        d.pop()
        d += elm.Line().left().length(2.2)
        d += elm.Resistor().down().toy(q.base).label("$R_B$")
        d += elm.Dot()
        d.push()
        d += elm.Line().right().tox(q.base)
        d.pop()
        d += elm.Capacitor().left().label("$C_1$")
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Resistor().down().at(q.emitter).label("$R_E$", loc="bot")
        d += elm.Ground()
        d += elm.Capacitor().right().at(q.collector).label("$C_2$")
        d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Emitter-Stabilized Bias Circuit", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-11.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_11_2():
    """Figure 11.2: Voltage-divider bias circuit and Thevenin DC equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().left().length(2.2)
        d += elm.Resistor().down().toy(q.base).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(q.base); d.pop()
        d += elm.Resistor().down().label("$R_2$")
        d += elm.Ground()
        d += elm.Resistor().down().at(q.emitter).label("$R_E$")
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Voltage-Divider Bias Amplifier", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Resistor().left().at(q.base).label("$R_{\\mathrm{Th}}$")
        d += elm.SourceV().down().reverse().label("$V_{\\mathrm{Th}}$")
        d += elm.Ground()
        d += elm.Resistor().down().at(q.emitter).label("$R_E$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Thévenin DC Equivalent Circuit", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-11.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_11_3():
    """Figure 11.3: Collector-to-base feedback and collector-emitter feedback bias."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Dot().at(q.collector)
        d.push()
        d += elm.Resistor().up().label("$R_C$", loc="bot")
        d += elm.Vdd().label("$+V_{CC}$")
        d.pop()
        d += elm.Line().left().length(1.8)
        d += elm.Resistor().down().toy(q.base).label("$R_B$")
        d += elm.Line().right().tox(q.base)
        d += elm.Ground().at(q.emitter)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Collector-to-Base Feedback Bias", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Dot().at(q.collector)
        d.push()
        d += elm.Resistor().up().label("$R_C$", loc="bot")
        d += elm.Vdd().label("$+V_{CC}$")
        d.pop()
        d += elm.Line().left().length(1.8)
        d += elm.Resistor().down().toy(q.base).label("$R_B$")
        d += elm.Line().right().tox(q.base)
        d += elm.Resistor().down().at(q.emitter).label("$R_E$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Collector-Emitter Feedback Bias", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-11.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_11_4():
    """Figure 11.4: DC load line on CE output characteristics and centered Q-point."""
    fig, ax = plt.subplots(figsize=(8.0, 4.6))
    fig.patch.set_facecolor("white")
    vce = np.linspace(0, 11.5, 200)
    for ib in [1, 2.5, 4, 5.5, 7, 8.5]:
        ax.plot(vce, ib * (1 - np.exp(-vce / 0.25)), color="#E2E8F0", lw=1.6)
    ax.plot([0, 10], [10, 0], color="#C62828", lw=2.5, label="DC Load Line")
    ax.plot(5, 5, "o", color="#1565C0", ms=7)
    ax.text(5.3, 5.3, "$Q(V_{CC}/2,\\, I_{C,\\mathrm{sat}}/2)$", fontweight="bold", color="#1565C0")
    ax.set_xlim(0, 12); ax.set_ylim(0, 12)
    ax.set_xlabel("$V_{CE}$ (V)"); ax.set_ylabel("$I_C$ (mA)")
    ax.set_title("BJT DC Load Line & Centered Q-Point", fontweight="bold")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    ax.legend(loc="upper right")
    fig.savefig("assets/Figure-11.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_11_5():
    """Figure 11.5: Temperature compensation techniques (forward diode, reverse diode, NTC)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.5))
    fig.patch.set_facecolor("white")
    for ax, elem, lbl, title in [
        (ax1, lambda: elm.Diode().down().label("$D$"), "", "(a) Forward-Biased Diode Comp."),
        (ax2, lambda: elm.Diode().down().reverse().label("$D_{\\mathrm{rev}}$"), "", "(b) Reverse-Biased Diode ($I_{CO}$)"),
        (ax3, lambda: elm.Thermistor().down().label("$R_{\\mathrm{NTC}}$"), "", "(c) NTC Thermistor Comp."),
    ]:
        with schemdraw.Drawing(show=False) as d:
            d.config(unit=2.2, fontsize=10)
            d += (q := elm.BjtNpn(circle=True))
            d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
            d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
            d += elm.Line().left().length(2.0)
            d += elm.Resistor().down().toy(q.base).label("$R_1$")
            d += elm.Dot()
            d.push(); d += elm.Line().right().tox(q.base); d.pop()
            d += elem()
            d += elm.Ground()
            d += elm.Resistor().down().at(q.emitter).label("$R_E$", loc="bot")
            d += elm.Ground()
            d.draw(show=False, canvas=ax)
            ax.set_aspect("equal")
        ax.set_title(title, fontweight="bold"); ax.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-11.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_11_1()
    draw_fig_11_2()
    draw_fig_11_3()
    draw_fig_11_4()
    draw_fig_11_5()
    print("Chapter 11 figures generated.")
