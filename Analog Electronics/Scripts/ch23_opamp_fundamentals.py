import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_23_1():
    """Figure 23.1: Op-amp IEEE symbol and four-stage internal block diagram."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [0.9, 1.4]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=11)
        d += (oa := elm.Opamp(leads=True))
        d += elm.Dot(open=True).at(oa.in2).label("$v_+$", loc="left")
        d += elm.Dot(open=True).at(oa.in1).label("$v_-$", loc="left")
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d += elm.Line().up().at(oa.vd).length(0.5); d += elm.Dot(open=True).label("$+V_{CC}$", loc="top")
        d += elm.Line().down().at(oa.vs).length(0.5); d += elm.Dot(open=True).label("$-V_{EE}$", loc="bot")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Op-Amp IEEE Symbol", fontweight="bold"); ax1.axis("off")

    ax2.set_xlim(0, 10); ax2.set_ylim(0, 4.5); ax2.axis("off")
    stages = [("Input\nDiff Amp", "#E3F2FD"), ("Gain Stage\n(+ Miller)", "#E8F5E9"),
              ("Level\nShifter", "#FFF8E1"), ("Class AB\nOutput", "#FFEBEE")]
    for i, (lbl, col) in enumerate(stages):
        x0 = 0.5 + i * 2.4
        ax2.add_patch(patches.FancyBboxPatch((x0, 1.4), 1.9, 1.6, boxstyle="round,pad=0.08", facecolor=col, edgecolor="#111827", lw=1.5))
        ax2.text(x0 + 0.95, 2.2, lbl, ha="center", va="center", fontsize=8.8, fontweight="bold")
        if i < 3:
            ax2.annotate("", xy=(x0 + 2.4, 2.2), xytext=(x0 + 1.9, 2.2), arrowprops=dict(arrowstyle="->", lw=1.6))
    ax2.set_title("(b) Four-Stage Internal Block Diagram ($\\mu$A741)", fontweight="bold")

    fig.tight_layout()
    fig.savefig("assets/Figure-23.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_23_2():
    """Figure 23.2: Inverting, non-inverting, and unity-gain voltage follower."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.5); d += elm.Ground()
        d += elm.Line().left().at(oa.in1).length(0.6)
        d.push(); d += elm.Dot(); d += elm.Line().up().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_f$"); d += elm.Line().down().toy(oa.out); d += elm.Dot(); d.pop()
        d += elm.Resistor().left().label("$R_1$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().at(oa.out).length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Inverting Amplifier", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Dot(open=True).at(oa.in2).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().left().at(oa.in1).length(0.6)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_1$"); d += elm.Ground(); d.pop()
        d += elm.Line().up().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_f$"); d += elm.Line().down().toy(oa.out); d += elm.Dot()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Non-Inverting Amplifier", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Dot(open=True).at(oa.in2).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().left().at(oa.in1).length(0.6)
        d += elm.Line().up().length(1.1); d += elm.Line().right().tox(oa.out); d += elm.Line().down().toy(oa.out); d += elm.Dot()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Unity-Gain Voltage Follower", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-23.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_23_3():
    """Figure 23.3: Inverting summing, differential subtractor, and 3-op-amp INA."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13.5, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.4); d += elm.Ground()
        d += elm.Line().left().at(oa.in1).length(0.5); d += elm.Dot()
        d.push(); d += elm.Line().up().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_f$"); d += elm.Line().down().toy(oa.out); d.pop()
        for dy, lbl in [(0.7, "$v_1$"), (0.0, "$v_2$"), (-0.7, "$v_n$")]:
            d.push(); d += elm.Line().up().length(dy); d += elm.Resistor().left(); d += elm.Dot(open=True).label(lbl, loc="left"); d.pop()
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Inverting Summing Amp", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Resistor().left().at(oa.in1).label("$R_1$"); d += elm.Dot(open=True).label("$v_1$", loc="left")
        d += elm.Line().up().at(oa.in1).length(1.1); d += elm.Resistor().right().tox(oa.out).label("$R_2$"); d += elm.Line().down().toy(oa.out)
        d += elm.Line().left().at(oa.in2).length(0.4)
        d.push(); d += elm.Resistor().down().label("$R_4$"); d += elm.Ground(); d.pop()
        d += elm.Resistor().left().label("$R_3$", loc="bot"); d += elm.Dot(open=True).label("$v_2$", loc="left")
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Differential (Subtractor) Amp", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=1.8, fontsize=9)
        d += (oa1 := elm.Opamp().label("$A_1$"))
        d += elm.Dot(open=True).at(oa1.in2).label("$v_1$", loc="left")
        d.move(dx=0, dy=-2.5)
        d += (oa2 := elm.Opamp().label("$A_2$"))
        d += elm.Dot(open=True).at(oa2.in1).label("$v_2$", loc="left")
        d += elm.Resistor().down().at(oa1.in1).toy(oa2.in2).label("$R_G$")
        d += elm.Resistor().right().at(oa1.out).label("$R$")
        d += (oa3 := elm.Opamp().anchor("in1").label("$A_3$"))
        d += elm.Dot(open=True).at(oa3.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Three-Op-Amp INA", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-23.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_23_4():
    """Figure 23.4: Practical Miller integrator and band-limited differentiator."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.2), gridspec_kw={"width_ratios": [1, 1.1]})
    fig.patch.set_facecolor("white")
    t = np.linspace(0, 2, 400)
    sq = np.where((t % 1.0) < 0.5, 1.0, -1.0)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.4); d += elm.Ground()
        d += elm.Line().left().at(oa.in1).length(0.5); d += elm.Dot()
        d.push(); d += elm.Line().up().length(1.1); d += elm.Capacitor().right().tox(oa.out).label("$C$"); d += elm.Line().down().toy(oa.out); d.pop()
        d += elm.Resistor().left().label("$R$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=axes[0, 0])
        axes[0, 0].set_aspect("equal")
    axes[0, 0].set_title("(a) Lossy Miller Integrator", fontweight="bold"); axes[0, 0].axis("off")
    tri = -(2 * np.abs(2 * (t - np.floor(t + 0.5))) - 1)
    axes[0, 1].plot(t, sq, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[0, 1].plot(t, tri, color="#1565C0", lw=2.3, label="$v_o$ (Triangular)")
    axes[0, 1].legend(loc="upper right", fontsize=8)
    axes[0, 1].spines["top"].set_visible(False); axes[0, 1].spines["right"].set_visible(False); axes[0, 1].grid(True, ls="--", alpha=0.4)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.4); d += elm.Ground()
        d += elm.Line().left().at(oa.in1).length(0.5); d += elm.Dot()
        d.push(); d += elm.Line().up().length(1.1); d += elm.Resistor().right().tox(oa.out).label("$R_f$"); d += elm.Line().down().toy(oa.out); d.pop()
        d += elm.Capacitor().left().label("$C$"); d += elm.Resistor().left().label("$R_s$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=axes[1, 0])
        axes[1, 0].set_aspect("equal")
    axes[1, 0].set_title("(b) Band-Limited Differentiator", fontweight="bold"); axes[1, 0].axis("off")
    spikes = sum(sgn * np.exp(-((t - tc) / 0.03)**2) for tc, sgn in [(0.5, 1.1), (1.0, -1.1), (1.5, 1.1)])
    axes[1, 1].plot(t, sq, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[1, 1].plot(t, spikes, color="#C62828", lw=2.2, label="$v_o$ (Spikes)")
    axes[1, 1].legend(loc="upper right", fontsize=8)
    axes[1, 1].spines["top"].set_visible(False); axes[1, 1].spines["right"].set_visible(False); axes[1, 1].grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-23.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_23_5():
    """Figure 23.5: Op-amp GBW Bode magnitude plot and slew-rate limiting."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    fig.patch.set_facecolor("white")
    f = np.logspace(0, 7, 400)
    ax1.plot(f, np.maximum(0, 100 - 10 * np.log10(1 + (f / 10.0)**2)), color="#1565C0", lw=2.4, label="Open-Loop $A_{OL}$")
    ax1.plot(f, np.maximum(0, 40 - 10 * np.log10(1 + (f / 1e4)**2)), color="#C62828", lw=2.4, label="Closed-Loop")
    ax1.set_xscale("log"); ax1.set_ylim(0, 110)
    ax1.set_title("(a) Open-Loop vs. Closed-Loop BW ($\\mathrm{GBW}$)", fontweight="bold"); ax1.legend(fontsize=8.5)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    th = np.linspace(0, 2 * np.pi, 400)
    tri = 2 * np.abs(2 * (th / (2 * np.pi) - np.floor(th / (2 * np.pi) + 0.5))) - 1
    ax2.plot(th, np.sin(th), ":", color="#64748B", lw=1.6, label="Ideal Sine")
    ax2.plot(th, -0.85 * tri, color="#C62828", lw=2.3, label="Slew-Limited ($\\pm\\mathrm{SR}$)")
    ax2.set_title("(b) Slew-Rate Limiting", fontweight="bold"); ax2.legend(fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-23.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_23_1()
    draw_fig_23_2()
    draw_fig_23_3()
    draw_fig_23_4()
    draw_fig_23_5()
    print("Chapter 23 figures generated.")
