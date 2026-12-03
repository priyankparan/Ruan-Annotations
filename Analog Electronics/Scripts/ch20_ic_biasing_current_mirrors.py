import os
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_20_1():
    """Figure 20.1: Basic BJT current mirror and Widlar current source."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (q1 := elm.BjtNpn(circle=True).flip().label("$Q_1$"))
        d += elm.Resistor().up().at(q1.collector).label("$R_{\\mathrm{REF}}$"); d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Line().right().at(q1.base).length(2.0)
        d += (q2 := elm.BjtNpn(circle=True).anchor("base").label("$Q_2$", loc="right"))
        d += elm.Line().up().at(q2.collector).length(1.0); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Line().right().at(q1.emitter).tox(q2.emitter); d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Basic BJT Current Mirror", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += (q1 := elm.BjtNpn(circle=True).flip().label("$Q_1$"))
        d += elm.Resistor().up().at(q1.collector).label("$R_{\\mathrm{REF}}$"); d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Line().right().at(q1.base).length(2.0)
        d += (q2 := elm.BjtNpn(circle=True).anchor("base").label("$Q_2$", loc="right"))
        d += elm.Line().up().at(q2.collector).length(1.0); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Resistor().down().at(q2.emitter).label("$R_E$", loc="bot")
        d += elm.Line().left().tox(q1.emitter); d += elm.Line().up().toy(q1.emitter)
        d += elm.Ground().at(q1.emitter)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Widlar Current Source ($R_E$)", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-20.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_20_2():
    """Figure 20.2: Wilson BJT current mirror and cascode BJT current mirror."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.0))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (q1 := elm.BjtNpn(circle=True).flip().label("$Q_1$"))
        d += elm.Line().right().at(q1.base).length(2.0)
        d += (q2 := elm.BjtNpn(circle=True).anchor("base").label("$Q_2$", loc="right"))
        d += (q3 := elm.BjtNpn(circle=True).at(q2.collector).anchor("emitter").label("$Q_3$", loc="right"))
        d += elm.Line().up().at(q3.collector).length(0.6); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Line().up().at(q1.collector).toy(q3.base)
        d += elm.Dot().push(); d += elm.Line().right().tox(q3.base); d.pop()
        d += elm.Line().up().length(0.8); d += elm.Dot(open=True).label("$I_{\\mathrm{REF}}$", loc="top")
        d += elm.Line().right().at(q1.emitter).tox(q2.emitter); d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Wilson BJT Current Mirror", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (q1 := elm.BjtNpn(circle=True).flip().label("$Q_1$"))
        d += elm.Line().right().at(q1.base).length(2.0)
        d += (q2 := elm.BjtNpn(circle=True).anchor("base").label("$Q_2$", loc="right"))
        d += (q3 := elm.BjtNpn(circle=True).flip().at(q1.collector).anchor("emitter").label("$Q_3$"))
        d += elm.Line().right().at(q3.base).length(2.0)
        d += (q4 := elm.BjtNpn(circle=True).anchor("base").label("$Q_4$", loc="right"))
        d += elm.Line().up().at(q3.collector).length(0.6); d += elm.Dot(open=True).label("$I_{\\mathrm{REF}}$", loc="top")
        d += elm.Line().up().at(q4.collector).length(0.6); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Line().right().at(q1.emitter).tox(q2.emitter); d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Cascode BJT Current Mirror", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-20.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_20_3():
    """Figure 20.3: CMOS current mirror topologies (basic, cascode, Wilson)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.5))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (m1 := elm.NFet().flip().label("$M_1$"))
        d += elm.Line().right().at(m1.gate).length(1.8)
        d += (m2 := elm.NFet().anchor("gate").label("$M_2$", loc="right"))
        d += elm.Line().up().at(m1.drain).length(0.8); d += elm.Dot(open=True).label("$I_{\\mathrm{REF}}$", loc="top")
        d += elm.Line().up().at(m2.drain).length(0.8); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Line().right().at(m1.source).tox(m2.source); d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Basic NMOS Mirror", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (m1 := elm.NFet().flip().label("$M_1$"))
        d += elm.Line().right().at(m1.gate).length(1.8)
        d += (m2 := elm.NFet().anchor("gate").label("$M_2$", loc="right"))
        d += (m3 := elm.NFet().flip().at(m1.drain).anchor("source").label("$M_3$"))
        d += elm.Line().right().at(m3.gate).length(1.8)
        d += (m4 := elm.NFet().anchor("gate").label("$M_4$", loc="right"))
        d += elm.Line().up().at(m3.drain).length(0.6); d += elm.Dot(open=True).label("$I_{\\mathrm{REF}}$", loc="top")
        d += elm.Line().up().at(m4.drain).length(0.6); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Line().right().at(m1.source).tox(m2.source); d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) NMOS Cascode Mirror", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (m1 := elm.NFet().flip().label("$M_1$"))
        d += elm.Line().right().at(m1.gate).length(1.8)
        d += (m2 := elm.NFet().anchor("gate").label("$M_2$", loc="right"))
        d += (m3 := elm.NFet().at(m2.drain).anchor("source").label("$M_3$", loc="right"))
        d += elm.Line().up().at(m3.drain).length(0.6); d += elm.Dot(open=True).label("$I_O$", loc="top")
        d += elm.Line().up().at(m1.drain).toy(m3.gate)
        d += elm.Line().right().tox(m3.gate)
        d += elm.Line().right().at(m1.source).tox(m2.source); d += elm.Ground()
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) NMOS Wilson Mirror", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-20.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_20_4():
    """Figure 20.4: NMOS CS amplifiers with integrated active loads."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.5, 4.8))
    fig.patch.set_facecolor("white")

    for ax, load_fn, title in [
        (ax1, lambda: elm.NFet().label("$M_2$", loc="right"), "(a) Diode-Connected NMOS Load"),
        (ax2, lambda: elm.NFet().label("$M_2$ (Dep)", loc="right"), "(b) Depletion-NMOS Load"),
        (ax3, lambda: elm.PFet().label("$M_2$ (PMOS)", loc="right"), "(c) PMOS Current-Source Load"),
    ]:
        with schemdraw.Drawing(show=False) as d:
            d.config(unit=2.2, fontsize=9.5)
            d += (m1 := elm.NFet().label("$M_1$", loc="right"))
            d += elm.Ground().at(m1.source)
            d += elm.Dot(open=True).at(m1.gate).label("$v_{\\mathrm{in}}$", loc="left")
            d += (m2 := load_fn().at(m1.drain).anchor("source" if ax != ax3 else "drain"))
            d += elm.Vdd().at(m2.drain if ax != ax3 else m2.source).label("$+V_{DD}$")
            d += elm.Dot(open=True).at(m1.drain).label("$v_o$", loc="right")
            d.draw(show=False, canvas=ax)
            ax.set_aspect("equal")
        ax.set_title(title, fontweight="bold"); ax.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-20.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_20_5():
    """Figure 20.5: Multi-output CMOS current-steering network."""
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (m1 := elm.NFet().flip().label("$M_1$"))
        d += elm.Line().up().at(m1.drain).length(0.8); d += elm.Dot(open=True).label("$I_{\\mathrm{REF}}$", loc="top")
        d += elm.Line().right().at(m1.gate).length(1.8)
        d += (m2 := elm.NFet().anchor("gate").label("$M_2$", loc="right"))
        d += elm.Line().up().at(m2.drain).length(0.8); d += elm.Dot(open=True).label("$I_1$", loc="top")
        d += elm.Line().right().at(m2.gate).length(1.8)
        d += (m3 := elm.NFet().anchor("gate").label("$M_3$", loc="right"))
        d += (m4 := elm.PFet().flip().at(m3.drain).anchor("drain").label("$M_4$"))
        d += elm.Vdd().at(m4.source).label("$+V_{DD}$")
        d += elm.Line().right().at(m4.gate).length(1.8)
        d += (m5 := elm.PFet().anchor("gate").label("$M_5$", loc="right"))
        d += elm.Vdd().at(m5.source).label("$+V_{DD}$")
        d += elm.Dot(open=True).at(m5.drain).label("$I_3$", loc="bot")
        d += elm.Line().right().at(m1.source).tox(m3.source); d += elm.Ground()
        d.save("assets/Figure-20.5.png", dpi=300)


if __name__ == "__main__":
    draw_fig_20_1()
    draw_fig_20_2()
    draw_fig_20_3()
    draw_fig_20_4()
    draw_fig_20_5()
    print("Chapter 20 figures generated.")
