import os
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_14_1():
    """Figure 14.1: Bypassed Common-Source (CS) amplifier and midband Hybrid-pi equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Resistor().up().at(m.drain).label("$R_D$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(m.gate).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(m.gate); d.pop()
        d.push(); d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left"); d.pop()
        d += elm.Resistor().down().label("$R_2$"); d += elm.Ground()
        d.push(); d += elm.Dot().at(m.source); d += elm.Resistor().down().label("$R_S$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().at(m.source).length(1.2); d += elm.Capacitor().down().label("$C_S$", loc="bot"); d += elm.Ground()
        d += elm.Capacitor().right().at(m.drain).label("$C_{C2}$"); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Bypassed Common-Source (CS) Amplifier", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_G$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.6)
        d += elm.SourceControlledI().down().label("$g_m v_{gs}$")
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
    fig.savefig("assets/Figure-14.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_14_2():
    """Figure 14.2: CS amplifier with unbypassed RS and midband T-model equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Resistor().up().at(m.drain).label("$R_D$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(m.gate).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(m.gate); d.pop()
        d.push(); d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left"); d.pop()
        d += elm.Resistor().down().label("$R_2$"); d += elm.Ground()
        d += elm.Resistor().down().at(m.source).label("$R_S$", loc="bot"); d += elm.Ground()
        d += elm.Capacitor().right().at(m.drain).label("$C_{C2}$"); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) CS Amplifier with Unbypassed $R_S$", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_G$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$1/g_m$"); d += elm.Resistor().down().label("$R_S$"); d += elm.Ground(); d.pop()
        d += elm.SourceControlledI().up().reverse().label("$i_d$")
        d += elm.Line().right().length(1.4)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R'_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Midband T-Model Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-14.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_14_3():
    """Figure 14.3: Common-Drain (Source Follower) schematic and T-model equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Line().up().at(m.drain).length(1.2)
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().left().length(2.0)
        d += elm.Resistor().down().toy(m.gate).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(m.gate); d.pop()
        d.push(); d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left"); d.pop()
        d += elm.Resistor().down().label("$R_2$"); d += elm.Ground()
        d += elm.Dot().at(m.source)
        d.push(); d += elm.Resistor().down().label("$R_S$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().right().label("$C_{C2}$"); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Common-Drain (Source Follower)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_G$"); d += elm.Ground(); d.pop()
        d += elm.Resistor().right().label("$1/g_m$")
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_S\\parallel R_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.8); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Source-Follower T-Model Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-14.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_14_4():
    """Figure 14.4: Common-Gate (CG) amplifier schematic and T-model equivalent."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (m := elm.NFet())
        d += elm.Resistor().up().at(m.drain).label("$R_D$", loc="bot")
        d.push(); d += elm.Vdd().label("$+V_{DD}$"); d.pop()
        d += elm.Line().left().length(2.2)
        d += elm.Resistor().down().toy(m.gate).label("$R_1$")
        d += elm.Dot()
        d.push(); d += elm.Line().right().tox(m.gate); d.pop()
        d.push(); d += elm.Line().right().length(1.0); d += elm.Capacitor().down().label("$C_G$"); d += elm.Ground(); d.pop()
        d += elm.Resistor().down().label("$R_2$"); d += elm.Ground()
        d += elm.Dot().at(m.source)
        d.push(); d += elm.Resistor().down().label("$R_S$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().left().label("$C_{C1}$"); d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Capacitor().right().at(m.drain).label("$C_{C2}$"); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Common-Gate (CG) Amplifier", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$v_{\\mathrm{in}}$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_S$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$1/g_m$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.SourceControlledI().up().reverse().label("$i_d$")
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_D\\parallel R_L$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) CG Midband T-Model Equivalent", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-14.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_14_1()
    draw_fig_14_2()
    draw_fig_14_3()
    draw_fig_14_4()
    print("Chapter 14 figures generated.")
