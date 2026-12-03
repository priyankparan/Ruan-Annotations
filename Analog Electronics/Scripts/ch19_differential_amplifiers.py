import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_19_1():
    """Figure 19.1: Basic BJT differential pair and current-steering transfer curves."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (q1 := elm.BjtNpn(circle=True).label("$Q_1$"))
        d += elm.Dot(open=True).at(q1.base).label("$v_1$", loc="left")
        d += elm.Resistor().up().at(q1.collector).label("$R_C$")
        d += elm.Line().right().length(2.4)
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().right().length(2.4)
        d += elm.Resistor().down().label("$R_C$", loc="bot")
        d += (q2 := elm.BjtNpn(circle=True).flip().anchor("collector").label("$Q_2$", loc="right"))
        d += elm.Dot(open=True).at(q2.base).label("$v_2$", loc="right")
        d += elm.Line().right().at(q1.emitter).tox(q2.emitter)
        d += elm.Dot().at((2.4, -0.55))
        d += elm.SourceI().down().label("$I_{EE}$", loc="bot")
        d += elm.Dot(open=True).label("$-V_{EE}$", loc="bot")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Basic BJT Differential Pair", fontweight="bold"); ax1.axis("off")

    x = np.linspace(-6, 6, 300)
    ax2.plot(x, 1.0 / (1.0 + np.exp(-x)), color="#1565C0", lw=2.4, label="$I_{C1}/I_{EE}$")
    ax2.plot(x, 1.0 / (1.0 + np.exp(x)), color="#C62828", lw=2.4, label="$I_{C2}/I_{EE}$")
    ax2.axvline(4, color="#64748B", ls=":"); ax2.axvline(-4, color="#64748B", ls=":")
    ax2.set_xlabel("$v_{id}/V_T$"); ax2.set_ylabel("Normalized Current")
    ax2.set_title("(b) Current-Steering Transfer Curves", fontweight="bold"); ax2.legend(fontsize=9)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-19.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_19_2():
    """Figure 19.2: Differential-mode and common-mode half-circuit decomposition."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d += elm.Ground()
        d += elm.Ground().at(q.emitter)
        d += elm.Dot(open=True).at(q.base).label("$+v_{id}/2$", loc="left")
        d += elm.Dot(open=True).at(q.collector).label("$v_{od}/2$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Differential-Mode Half-Circuit", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d += elm.Ground()
        d += elm.Resistor().down().at(q.emitter).label("$2R_{EE}$", loc="bot")
        d += elm.Ground()
        d += elm.Dot(open=True).at(q.base).label("$v_{icm}$", loc="left")
        d += elm.Dot(open=True).at(q.collector).label("$v_{ocm}$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Common-Mode Half-Circuit", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-19.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_19_3():
    """Figure 19.3: Basic NMOS differential pair and current-steering curves."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (m1 := elm.NFet().label("$M_1$"))
        d += elm.Dot(open=True).at(m1.gate).label("$v_1$", loc="left")
        d += elm.Resistor().up().at(m1.drain).label("$R_D$")
        d += elm.Line().right().length(2.4)
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().right().length(2.4)
        d += elm.Resistor().down().label("$R_D$", loc="bot")
        d += (m2 := elm.NFet().flip().anchor("drain").label("$M_2$", loc="right"))
        d += elm.Dot(open=True).at(m2.gate).label("$v_2$", loc="right")
        d += elm.Line().right().at(m1.source).tox(m2.source)
        d += elm.Dot().at((2.4, -0.55))
        d += elm.SourceI().down().label("$I_{SS}$", loc="bot")
        d += elm.Dot(open=True).label("$-V_{SS}$", loc="bot")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Basic NMOS Differential Pair", fontweight="bold"); ax1.axis("off")

    x = np.linspace(-2.2, 2.2, 300)
    s2 = np.sqrt(2)
    id1 = np.where(x <= -s2, 0.0, np.where(x >= s2, 1.0, 0.5 + 0.5 * x * np.sqrt(np.maximum(0, 1 - (x/2)**2))))
    ax2.plot(x, id1, color="#1565C0", lw=2.4, label="$i_{D1}/I_{SS}$")
    ax2.plot(x, 1.0 - id1, color="#C62828", lw=2.4, label="$i_{D2}/I_{SS}$")
    ax2.axvline(s2, color="#64748B", ls=":"); ax2.axvline(-s2, color="#64748B", ls=":")
    ax2.set_xlabel("$v_{id}/V_{OV}$"); ax2.set_ylabel("Normalized Current")
    ax2.set_title("(b) NMOS Current-Steering Curves", fontweight="bold"); ax2.legend(fontsize=9)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-19.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_19_4():
    """Figure 19.4: BJT and NMOS differential pairs with current-mirror active loads."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (q1 := elm.BjtNpn(circle=True).label("$Q_1$"))
        d += (q3 := elm.BjtPnp(circle=True).at(q1.collector).anchor("collector").label("$Q_3$"))
        d += elm.Vdd().at(q3.emitter).label("$+V_{CC}$")
        d += elm.Line().right().at(q3.base).length(2.2)
        d += (q4 := elm.BjtPnp(circle=True).flip().anchor("base").label("$Q_4$", loc="right"))
        d += elm.Vdd().at(q4.emitter).label("$+V_{CC}$")
        d += (q2 := elm.BjtNpn(circle=True).flip().at(q4.collector).anchor("collector").label("$Q_2$", loc="right"))
        d += elm.Line().right().at(q1.emitter).tox(q2.emitter)
        d += elm.SourceI().down().at((1.8, -0.5)).label("$I_{EE}$", loc="bot")
        d += elm.Dot(open=True).at(q4.collector).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) BJT Pair + PNP Active Load", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (m1 := elm.NFet().label("$M_1$"))
        d += (m3 := elm.PFet().at(m1.drain).anchor("drain").label("$M_3$"))
        d += elm.Vdd().at(m3.source).label("$+V_{DD}$")
        d += elm.Line().right().at(m3.gate).length(2.2)
        d += (m4 := elm.PFet().flip().anchor("gate").label("$M_4$", loc="right"))
        d += elm.Vdd().at(m4.source).label("$+V_{DD}$")
        d += (m2 := elm.NFet().flip().at(m4.drain).anchor("drain").label("$M_2$", loc="right"))
        d += elm.Line().right().at(m1.source).tox(m2.source)
        d += elm.SourceI().down().at((1.8, -0.5)).label("$I_{SS}$", loc="bot")
        d += elm.Dot(open=True).at(m4.drain).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) NMOS Pair + PMOS Active Load", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-19.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_19_1()
    draw_fig_19_2()
    draw_fig_19_3()
    draw_fig_19_4()
    print("Chapter 19 figures generated.")
