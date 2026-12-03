import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_12_1():
    """Figure 12.1: JFET fixed-bias and self-bias circuits."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += (j := elm.JFetN())
        d += elm.Resistor().up().at(j.drain).label("$R_D$", loc="bot")
        d += elm.Vdd().label("$+V_{DD}$")
        d += elm.Ground().at(j.source)
        d += elm.Line().left().at(j.gate).length(1.2)
        d += elm.Resistor().down().label("$R_G$")
        d += elm.Dot(open=True).label("$-V_{GG}$", loc="bot")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) JFET Fixed-Bias Circuit", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += (j := elm.JFetN())
        d += elm.Resistor().up().at(j.drain).label("$R_D$", loc="bot")
        d += elm.Vdd().label("$+V_{DD}$")
        d += elm.Resistor().down().at(j.source).label("$R_S$", loc="bot")
        d += elm.Ground()
        d += elm.Line().left().at(j.gate).length(1.2)
        d += elm.Resistor().down().label("$R_G$")
        d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) JFET Self-Bias Circuit", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-12.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_12_2():
    """Figure 12.2: Universal FET bias circuits (voltage-divider, drain-feedback, current-source)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Resistor().up().at(m.drain).label("$R_D$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(m.gate).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(m.gate); d.pop()
        d += elm.Resistor().down().label("$R_2$")
        d += elm.Ground()
        d += elm.Resistor().down().at(m.source).label("$R_S$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Voltage-Divider Bias", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Dot().at(m.drain)
        d.push()
        d += elm.Resistor().up().label("$R_D$", loc="bot")
        d += elm.Vdd().label("$+V_{DD}$")
        d.pop()
        d += elm.Line().left().length(1.8)
        d += elm.Resistor().down().toy(m.gate).label("$R_G$")
        d += elm.Line().right().tox(m.gate)
        d += elm.Ground().at(m.source)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Drain-Feedback Bias", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Resistor().up().at(m.drain).label("$R_D$", loc="bot")
        d += elm.Vdd().label("$+V_{DD}$")
        d += elm.SourceI().down().at(m.source).label("$I_{SS}$", loc="bot")
        d += elm.Dot(open=True).label("$-V_{SS}$", loc="bot")
        d += elm.Line().left().at(m.gate).length(1.0)
        d += elm.Ground()
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Current-Source Bias ($I_{SS}$)", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-12.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_12_3():
    """Figure 12.3: Graphical Q-point determination on (VGS, ID) plane."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    fig.patch.set_facecolor("white")
    vgs = np.linspace(-4.0, 0, 200)
    ax1.plot(vgs, 8.0 * (1 + vgs / 4.0)**2, color="#1565C0", lw=2.3, label="Shockley Curve")
    id_line = np.linspace(0, 8.0, 100)
    ax1.plot(-0.5 * id_line, id_line, color="#C62828", lw=2.0, label="Bias Line $V_{GS}=-I_D R_S$")
    ax1.plot(-1.38, 2.76, "o", color="#111827", ms=6); ax1.text(-1.2, 3.0, "$Q$", fontweight="bold")
    ax1.set_title("(a) JFET Self-Bias Q-Point", fontweight="bold"); ax1.legend(fontsize=8.5)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    vgs2 = np.linspace(1.0, 5.0, 200)
    ax2.plot(vgs2, 0.55 * (vgs2 - 1.0)**2, color="#1565C0", lw=2.3, label="NMOS Transfer")
    v_line = np.linspace(0, 4.0, 100)
    ax2.plot(v_line, (4.0 - v_line) / 0.5, color="#C62828", lw=2.0, label="Bias Line")
    ax2.plot(2.75, 2.5, "o", color="#111827", ms=6); ax2.text(2.9, 2.7, "$Q$", fontweight="bold")
    ax2.set_title("(b) NMOS Voltage-Divider Q-Point", fontweight="bold"); ax2.legend(fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-12.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_12_4():
    """Figure 12.4: FET DC load line on (VDS, ID) output characteristics."""
    fig, ax = plt.subplots(figsize=(8.0, 4.5))
    fig.patch.set_facecolor("white")
    vds = np.linspace(0, 11.5, 200)
    for vov in [1.2, 2.0, 2.8, 3.5]:
        ax.plot(vds, np.where(vds < vov, 0.6*(2*vov*vds - vds**2), 0.6*vov**2), color="#E2E8F0", lw=1.7)
    vb = np.linspace(0, 4.0, 100)
    ax.plot(vb, 0.6 * vb**2, "--", color="#64748B", lw=1.4, label="$V_{DS,\\mathrm{sat}} = V_{GS} - V_{tn}$")
    ax.plot([0, 10], [8.0, 0], color="#C62828", lw=2.4, label="DC Load Line")
    ax.plot(5.2, 3.84, "o", color="#1565C0", ms=7); ax.text(5.45, 4.1, "$Q(V_{DSQ}, I_{DQ})$", fontweight="bold", color="#1565C0")
    ax.set_xlim(0, 12); ax.set_ylim(0, 10)
    ax.set_xlabel("$V_{DS}$ (V)"); ax.set_ylabel("$I_D$ (mA)")
    ax.set_title("FET DC Load Line & Saturation-Region Q-Point", fontweight="bold")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    ax.legend(loc="upper right", fontsize=8.5)
    fig.savefig("assets/Figure-12.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_12_5():
    """Figure 12.5: Positive-supply biasing of PMOS and PNP transistors."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (m := elm.PFet())
        d += elm.Resistor().up().at(m.source).label("$R_S$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(m.gate).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(m.gate); d.pop()
        d += elm.Resistor().down().label("$R_2$")
        d += elm.Ground()
        d += elm.Resistor().down().at(m.drain).label("$R_D$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) PMOS Voltage-Divider Bias", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtPnp(circle=True))
        d += elm.Resistor().up().at(q.emitter).label("$R_E$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(q.base).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(q.base); d.pop()
        d += elm.Resistor().down().label("$R_2$")
        d += elm.Ground()
        d += elm.Resistor().down().at(q.collector).label("$R_C$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) PNP BJT Voltage-Divider Bias", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-12.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_12_1()
    draw_fig_12_2()
    draw_fig_12_3()
    draw_fig_12_4()
    draw_fig_12_5()
    print("Chapter 12 figures generated.")
