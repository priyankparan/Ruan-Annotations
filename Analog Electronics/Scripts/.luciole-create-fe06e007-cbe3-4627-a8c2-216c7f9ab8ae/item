import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_13_1():
    """Figure 13.1: Unbypassed CE amplifier schematic and midband T-model equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(q.base).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(q.base); d.pop()
        d.push(); d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left"); d.pop()
        d += elm.Resistor().down().label("$R_2$")
        d += elm.Ground()
        d += elm.Resistor().down().at(q.emitter).label("$R_E$", loc="bot")
        d += elm.Ground()
        d += elm.Capacitor().right().at(q.collector).label("$C_{C2}$")
        d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) CE Amplifier with Unbypassed $R_E$", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(1.0)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_B$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Dot()
        d.push()
        d += elm.Resistor().down().label("$r_e$")
        d += elm.Resistor().down().label("$R_E$")
        d += elm.Ground()
        d.pop()
        d += elm.SourceControlledI().up().reverse().label("$\\alpha i_e$")
        d += elm.Line().right().length(1.4)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R'_L = R_C\\parallel R_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.8); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Midband T-Model Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-13.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_13_2():
    """Figure 13.2: Bypassed CE amplifier schematic and midband Hybrid-pi equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(q.base).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(q.base); d.pop()
        d.push(); d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left"); d.pop()
        d += elm.Resistor().down().label("$R_2$")
        d += elm.Ground()
        d.push(); d += elm.Dot().at(q.emitter); d += elm.Resistor().down().label("$R_E$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().at(q.emitter).length(1.2); d += elm.Capacitor().down().label("$C_E$", loc="bot"); d += elm.Ground()
        d += elm.Capacitor().right().at(q.collector).label("$C_{C2}$")
        d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Bypassed CE Amplifier ($C_E$)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_B$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$r_\\pi$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.SourceControlledI().down().label("$g_m v_\\pi$")
        d += elm.Ground()
        d.move(dx=0, dy=2.2)
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$r_o$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R'_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Midband Hybrid-$\\pi$ Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-13.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_13_3():
    """Figure 13.3: Common-Collector (Emitter Follower) schematic and small-signal model."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Line().up().at(q.collector).length(1.2)
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(q.base).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(q.base); d.pop()
        d.push(); d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left"); d.pop()
        d += elm.Resistor().down().label("$R_2$"); d += elm.Ground()
        d += elm.Dot().at(q.emitter)
        d.push(); d += elm.Resistor().down().label("$R_E$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().right().label("$C_{C2}$"); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Common-Collector (Emitter Follower)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_B$"); d += elm.Ground(); d.pop()
        d += elm.Resistor().right().label("$r_\\pi$")
        d.push(); d += elm.Dot(); d += elm.SourceControlledI().up().reverse().label("$\\beta i_b$")
        d += elm.Ground(); d.pop()
        d.push(); d += elm.Resistor().down().label("$R_E\\parallel R_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.8); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Emitter-Follower Small-Signal Model", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-13.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_13_4():
    """Figure 13.4: Common-Base (CB) amplifier schematic and T-model equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d += elm.Line().left().length(2.2)
        d += elm.Resistor().down().toy(q.base).label("$R_1$")
        d += elm.Dot()
        d.push()
        d += elm.Line().right().tox(q.base)
        d.pop()
        d.push()
        d += elm.Line().right().length(1.0); d += elm.Capacitor().down().label("$C_B$"); d += elm.Ground()
        d.pop()
        d += elm.Resistor().down().label("$R_2$"); d += elm.Ground()
        d += elm.Dot().at(q.emitter)
        d.push(); d += elm.Resistor().down().label("$R_E$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Capacitor().right().at(q.collector).label("$C_{C2}$"); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Common-Base (CB) Amplifier", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_E$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$r_e$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.SourceControlledI().up().reverse().label("$\\alpha i_e$")
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_C\\parallel R_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) CB Midband T-Model Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-13.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_13_5():
    """Figure 13.5: Two-port small-signal voltage amplifier equivalent with source and load."""
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_s$")
        d += elm.Resistor().right().label("$R_{\\mathrm{sig}}$")
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$R_{\\mathrm{in}}$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d.move(dx=1.5, dy=0)
        d += elm.SourceControlledV().down().reverse().label("$A_{vo} v_i$")
        d += elm.Line().right().length(3.5)
        d.move(dx=-3.5, dy=2.5)
        d += elm.Resistor().right().label("$R_{\\mathrm{out}}$")
        d += elm.Line().right().length(1.0)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d.save("assets/Figure-13.5.png", dpi=300)


def draw_fig_13_6():
    """Figure 13.6: DC load line vs steeper AC load line intersecting at Q-point."""
    fig, ax = plt.subplots(figsize=(8.2, 4.6))
    fig.patch.set_facecolor("white")
    ax.plot([0, 10], [8, 0], color="#1565C0", lw=2.2, label="DC Load Line (slope $-1/R_{\\mathrm{dc}}$)")
    vq, iq = 4.5, 4.4
    ax.plot([vq - 3.0, vq + 2.2], [iq + 6.0, 0], color="#C62828", lw=2.4, label="AC Load Line (slope $-1/R_{\\mathrm{ac}}$)")
    ax.plot(vq, iq, "o", color="#111827", ms=7)
    ax.text(vq + 0.3, iq + 0.3, "$Q(V_{CEQ}, I_{CQ})$", fontweight="bold")
    ax.set_xlim(0, 12); ax.set_ylim(0, 12)
    ax.set_xlabel("$V_{CE}$ (V)"); ax.set_ylabel("$I_C$ (mA)")
    ax.set_title("DC Load Line vs. Steeper AC Load Line", fontweight="bold")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    ax.legend(loc="upper right", fontsize=9)
    fig.savefig("assets/Figure-13.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_13_1()
    draw_fig_13_2()
    draw_fig_13_3()
    draw_fig_13_4()
    draw_fig_13_5()
    draw_fig_13_6()
    print("Chapter 13 figures generated.")
