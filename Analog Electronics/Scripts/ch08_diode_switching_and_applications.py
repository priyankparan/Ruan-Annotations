import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_8_1():
    """Figure 8.1: Diode switching transient test circuit, iD(t), and vD(t)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [0.9, 1.2, 1.2]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.SourceV().up().label("$+V_F/-V_R$")
        d += elm.Resistor().right().label("$R$")
        d += elm.Diode().down().label("$D$")
        d += elm.Line().left()
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Switching Test Circuit", fontweight="bold"); ax1.axis("off")

    t = np.linspace(0, 4.0, 400)
    t0, ts = 1.0, 1.0
    id_ = np.where(t < t0, 1.0, np.where(t < t0 + ts, -1.0, -1.0 * np.exp(-(t - (t0 + ts)) / 0.28)))
    ax2.plot(t, id_, color="#1565C0", lw=2.3)
    ax2.axhline(0, color="#111827", lw=1.0)
    ax2.axvline(t0, color="#64748B", ls=":"); ax2.axvline(t0 + ts, color="#64748B", ls=":")
    ax2.text(0.5, 1.08, "$I_F$", ha="center", fontweight="bold", color="#1565C0")
    ax2.text(1.5, -1.2, "$-I_R$", ha="center", fontweight="bold", color="#C62828")
    ax2.set_ylim(-1.4, 1.3); ax2.set_title("(b) Reverse Recovery Current", fontweight="bold")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    vd = np.where(t < t0 + ts, 0.35, -1.0 * (1 - np.exp(-(t - (t0 + ts)) / 0.28)))
    ax3.plot(t, vd, color="#C62828", lw=2.3)
    ax3.axhline(0, color="#111827", lw=1.0)
    ax3.set_ylim(-1.3, 0.8); ax3.set_title("(c) Diode Terminal Voltage", fontweight="bold")
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False); ax3.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-8.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_8_2():
    """Figure 8.2: Power-supply diode OR-ing, reverse-polarity protection, and freewheeling diode."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += elm.Dot(open=True).label("$V_1$", loc="left")
        d += elm.Diode().right().label("$D_1$")
        d.push()
        d += elm.Dot()
        d += elm.Line().right().length(0.8)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Ground()
        d.pop()
        d += elm.Line().down().length(1.5)
        d += elm.Diode().left().reverse().label("$D_2$", loc="bot")
        d += elm.Dot(open=True).label("$V_2$", loc="left")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Diode OR-ing Network", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.SourceV().up().label("$V_{\\mathrm{in}}$")
        d += elm.Diode().right().label("$D_{\\mathrm{ser}}$")
        d += elm.Resistor().down().label("Load", loc="bot")
        d += elm.Line().left()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Reverse-Polarity Protection", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += elm.Vdd().label("$+V_{CC}$")
        d.push()
        d += elm.Inductor2(loops=4).down().label("$L_{\\mathrm{coil}}$")
        d += elm.Dot()
        d.pop()
        d += elm.Line().right().length(1.4)
        d += elm.Diode().down().reverse().label("$D_{\\mathrm{FW}}$", loc="bot")
        d += elm.Line().left().length(1.4)
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Inductive Freewheeling Diode", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-8.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_8_3():
    """Figure 8.3: Positive peak detector and AM envelope detector."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.3))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Diode().right().label("$D$")
        d.push()
        d += elm.Dot()
        d += elm.Capacitor().down().label("$C_{\\mathrm{hold}}$")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Dot(open=True).label("$v_{\\mathrm{peak}}$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Positive Peak Detector", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{AM}}(t)$", loc="left")
        d += elm.Diode().right().label("$D$")
        d.push()
        d += elm.Dot()
        d += elm.Capacitor().down().label("$C$")
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.2)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().length(1.2)
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$m(t)$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) AM Envelope Detector", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-8.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_8_1()
    draw_fig_8_2()
    draw_fig_8_3()
    print("Chapter 8 figures generated.")
