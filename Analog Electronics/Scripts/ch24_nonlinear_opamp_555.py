import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_24_1():
    """Figure 24.1: Open-loop op-amp comparator, ideal VTC, and noise chatter."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Dot(open=True).at(oa.in2).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Dot(open=True).at(oa.in1).label("$V_{\\mathrm{ref}}$", loc="left")
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Open-Loop Comparator", fontweight="bold"); ax1.axis("off")

    ax2.plot([-1.8, 0.4, 0.4, 1.8], [-1.0, -1.0, 1.0, 1.0], color="#1565C0", lw=2.4)
    ax2.spines["left"].set_position("zero"); ax2.spines["bottom"].set_position("zero")
    ax2.spines["right"].set_visible(False); ax2.spines["top"].set_visible(False)
    ax2.set_title("(b) Ideal Step VTC", fontweight="bold")

    t = np.linspace(0, 2, 400)
    np.random.seed(42)
    vn = 0.8 * np.sin(np.pi * t) + 0.14 * np.random.randn(len(t))
    ax3.plot(t, vn, color="#64748B", lw=1.2, label="$v_{\\mathrm{in}}$ + noise")
    ax3.plot(t, np.where(vn > 0.3, 1.0, -1.0), color="#C62828", lw=2.0, label="$v_o$ (chatter)")
    ax3.set_title("(c) Noise-Induced Transitions", fontweight="bold"); ax3.legend(fontsize=8)
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False); ax3.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-24.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_24_2():
    """Figure 24.2: Inverting and non-inverting Schmitt triggers and hysteresis loops."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Dot(open=True).at(oa.in1).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().left().at(oa.in2).length(0.6)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_1$"); d += elm.Ground(); d.pop()
        d += elm.Line().down().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_2$", loc="bot"); d += elm.Line().up().toy(oa.out)
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=axes[0, 0])
        axes[0, 0].set_aspect("equal")
    axes[0, 0].set_title("(a) Inverting Schmitt Trigger", fontweight="bold"); axes[0, 0].axis("off")
    axes[0, 1].plot([-1.8, 0.7, 0.7, 1.8], [1.0, 1.0, -1.0, -1.0], color="#1565C0", lw=2.2)
    axes[0, 1].plot([-1.8, -0.7, -0.7, 1.8], [1.0, 1.0, -1.0, -1.0], color="#C62828", lw=2.2)
    axes[0, 1].spines["left"].set_position("zero"); axes[0, 1].spines["bottom"].set_position("zero")
    axes[0, 1].spines["right"].set_visible(False); axes[0, 1].spines["top"].set_visible(False)
    axes[0, 1].set_title("Clockwise Hysteresis Loop", fontweight="bold")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in1).length(0.5); d += elm.Ground()
        d += elm.Line().left().at(oa.in2).length(0.5)
        d.push(); d += elm.Dot(); d += elm.Line().down().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_2$", loc="bot"); d += elm.Line().up().toy(oa.out); d.pop()
        d += elm.Resistor().left().label("$R_1$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=axes[1, 0])
        axes[1, 0].set_aspect("equal")
    axes[1, 0].set_title("(b) Non-Inverting Schmitt Trigger", fontweight="bold"); axes[1, 0].axis("off")
    axes[1, 1].plot([-1.8, 0.7, 0.7, 1.8], [-1.0, -1.0, 1.0, 1.0], color="#1565C0", lw=2.2)
    axes[1, 1].plot([-1.8, -0.7, -0.7, 1.8], [-1.0, -1.0, 1.0, 1.0], color="#C62828", lw=2.2)
    axes[1, 1].spines["left"].set_position("zero"); axes[1, 1].spines["bottom"].set_position("zero")
    axes[1, 1].spines["right"].set_visible(False); axes[1, 1].spines["top"].set_visible(False)
    axes[1, 1].set_title("Counter-Clockwise Hysteresis Loop", fontweight="bold")

    fig.tight_layout()
    fig.savefig("assets/Figure-24.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_24_3():
    """Figure 24.3: Op-amp astable multivibrator and waveforms."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.5))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in1).length(0.6)
        d.push(); d += elm.Dot(); d += elm.Capacitor().down().label("$C$"); d += elm.Ground(); d.pop()
        d += elm.Line().up().length(1.1); d += elm.Resistor().right().tox(oa.out).label("$R$"); d += elm.Line().down().toy(oa.out)
        d += elm.Line().left().at(oa.in2).length(0.5)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_1$"); d += elm.Ground(); d.pop()
        d += elm.Line().down().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_2$", loc="bot"); d += elm.Line().up().toy(oa.out)
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Op-Amp Astable Multivibrator", fontweight="bold"); ax1.axis("off")

    t = np.linspace(0, 2, 400)
    vo = np.where((t % 1.0) < 0.5, 1.0, -1.0)
    vc = np.where((t % 1.0) < 0.5, 1.0 - 1.5 * np.exp(-(t % 1.0) / 0.45), -1.0 + 1.5 * np.exp(-((t % 1.0) - 0.5) / 0.45))
    ax2.plot(t, vo, color="#1565C0", lw=2.2, label="$v_o(t)$")
    ax2.plot(t, vc, color="#C62828", lw=2.2, label="$v_C(t)$")
    ax2.set_title("(b) $v_C(t)$ & Square Wave $v_o(t)$", fontweight="bold"); ax2.legend(fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-24.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_24_4():
    """Figure 24.4: Two-op-amp triangular and square-wave generator."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (oa1 := elm.Opamp().label("$A_1$"))
        d += elm.Line().left().at(oa1.in1).length(0.4); d += elm.Ground()
        d += elm.Resistor().right().at(oa1.out).label("$R$")
        d += (oa2 := elm.Opamp().anchor("in1").label("$A_2$"))
        d += elm.Line().left().at(oa2.in2).length(0.4); d += elm.Ground()
        d += elm.Line().up().at(oa2.in1).length(1.1); d += elm.Capacitor().right().tox(oa2.out).label("$C$"); d += elm.Line().down().toy(oa2.out)
        d += elm.Dot(open=True).at(oa2.out).label("$v_{\\mathrm{tri}}$", loc="right")
        d += elm.Line().down().at(oa2.out).length(1.5); d += elm.Resistor().left().tox(oa1.in2).label("$R_2$", loc="bot"); d += elm.Line().up().toy(oa1.in2)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Two-Op-Amp Generator", fontweight="bold"); ax1.axis("off")

    t = np.linspace(0, 2, 400)
    sq = np.where((t % 1.0) < 0.5, 1.0, -1.0)
    tri = -(2 * np.abs(2 * (t - np.floor(t + 0.5))) - 1) * 0.75
    ax2.plot(t, sq, color="#1565C0", lw=2.2, label="$v_{\\mathrm{sq}}(t)$")
    ax2.plot(t, tri, color="#C62828", lw=2.4, label="$v_{\\mathrm{tri}}(t)$")
    ax2.set_title("(b) Synchronized Outputs", fontweight="bold"); ax2.legend(fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-24.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_24_5():
    """Figure 24.5: Op-amp precision rectifiers (super-diode, non-saturating, full-wave)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13.5, 4.2))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Dot(open=True).at(oa.in2).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Diode().right().at(oa.out).label("$D$")
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().down().length(1.2); d += elm.Line().left().tox(oa.in1); d += elm.Line().up().toy(oa.in1)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Super-Diode Half-Wave", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.4); d += elm.Ground()
        d += elm.Resistor().left().at(oa.in1).label("$R_1$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Diode().right().at(oa.out).reverse().label("$D_1$", loc="bot")
        d += elm.Diode().up().at(oa.out).label("$D_2$")
        d += elm.Resistor().left().tox(oa.in1).label("$R_2$"); d += elm.Line().down().toy(oa.in1)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Non-Saturating Precision Rect.", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=1.9, fontsize=9)
        d += (oa1 := elm.Opamp().label("$A_1$"))
        d += elm.Resistor().left().at(oa1.in1).label("$R$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Diode().right().at(oa1.out)
        d += elm.Resistor().right().label("$R/2$")
        d += (oa2 := elm.Opamp().anchor("in1").label("$A_2$"))
        d += elm.Dot(open=True).at(oa2.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Precision Full-Wave ($|v_{\\mathrm{in}}|$)", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-24.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_24_6():
    """Figure 24.6: Logarithmic and antilogarithmic (exponential) BJT-op-amp circuits."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.4); d += elm.Ground()
        d += elm.Resistor().left().at(oa.in1).label("$R$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += (q := elm.BjtNpn(circle=True).at(oa.out).anchor("emitter").flip().label("$Q$"))
        d += elm.Ground().at(q.base)
        d += elm.Line().left().at(q.collector).tox(oa.in1); d += elm.Line().down().toy(oa.in1)
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Logarithmic Amplifier", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.4); d += elm.Ground()
        d += (q := elm.BjtNpn(circle=True).at(oa.in1).anchor("collector").label("$Q$", loc="left"))
        d += elm.Dot(open=True).at(q.base).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Ground().at(q.emitter)
        d += elm.Line().up().at(oa.in1).length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_f$"); d += elm.Line().down().toy(oa.out)
        d += elm.Dot(open=True).at(oa.out).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Antilogarithmic Amplifier", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-24.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_24_7():
    """Figure 24.7: 555 Timer IC internal block diagram, monostable, and astable."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13.5, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Resistor().down().label("$5\\text{k}\\Omega$")
        d += elm.Dot(); d.push(); d += elm.Line().right().length(0.6); d += elm.Opamp().anchor("in1").label("C1"); d.pop()
        d += elm.Resistor().down().label("$5\\text{k}\\Omega$")
        d += elm.Dot(); d.push(); d += elm.Line().right().length(0.6); d += elm.Opamp().anchor("in2").label("C2"); d.pop()
        d += elm.Resistor().down().label("$5\\text{k}\\Omega$")
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) 555 Internal Divider & Comparators", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Resistor().down().label("$R_A$")
        d += elm.Dot().label("TH/DIS", loc="right")
        d += elm.Capacitor().down().label("$C$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Monostable Timing ($R_A, C$)", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Resistor().down().label("$R_A$")
        d += elm.Dot().label("DIS", loc="right")
        d += elm.Resistor().down().label("$R_B$")
        d += elm.Dot().label("TH/TR", loc="right")
        d += elm.Capacitor().down().label("$C$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) Astable Timing ($R_A, R_B, C$)", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-24.7.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_24_1()
    draw_fig_24_2()
    draw_fig_24_3()
    draw_fig_24_4()
    draw_fig_24_5()
    draw_fig_24_6()
    draw_fig_24_7()
    print("Chapter 24 figures generated.")
