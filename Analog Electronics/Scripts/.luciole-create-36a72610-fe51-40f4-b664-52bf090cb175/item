import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_4_1():
    """Figure 4.1: Bridge rectifier with shunt filter capacitor C and filtered output waveform."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.0, 1.35]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += (br := elm.Rectifier())
        d += elm.SourceSin().down().at((-2.2, 1.0)).label("$v_s$")
        d += elm.Line().right().tox(br.S); d += elm.Line().up().toy(br.S)
        d += elm.Line().up().at((-2.2, 1.0)).toy(br.N); d += elm.Line().right().tox(br.N)
        d += elm.Line().right().at(br.E).length(1.2)
        d.push()
        d += elm.Dot()
        d += elm.Capacitor().down().label("$C$")
        d += elm.Dot()
        d += elm.Ground()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().tox(br.W); d += elm.Line().up().toy(br.W)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Bridge Rectifier with Shunt $C$", fontweight="bold"); ax1.axis("off")

    t = np.linspace(0, 2.5, 600)
    v_rect = np.abs(np.sin(np.pi * t))
    v_out = np.zeros_like(t)
    vc = 0.0
    dt = t[1] - t[0]
    for i in range(len(t)):
        vc = v_rect[i] if v_rect[i] >= vc else vc * np.exp(-dt / 2.2)
        v_out[i] = vc
    ax2.plot(t, v_rect, ":", color="#64748B", lw=1.4, label="Unfiltered $|v_s|$")
    ax2.plot(t, v_out, color="#1565C0", lw=2.4, label="Filtered $v_L(t)$")
    ax2.axhline(1.0, color="#C62828", ls="--", lw=1.0)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.set_xlabel("Time $t$"); ax2.set_ylabel("$v_L(t)$")
    ax2.set_title("(b) Filtered Output Waveform", fontweight="bold")
    ax2.legend(loc="lower right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-4.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_4_2():
    """Figure 4.2: Linearized triangular ripple approximation."""
    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    fig.patch.set_facecolor("white")
    t_pts = [0, 0.15, 0.95, 1.10, 1.90, 2.05, 2.85, 3.0]
    v_pts = [0.85, 1.0, 0.72, 1.0, 0.72, 1.0, 0.72, 0.95]
    ax.plot(t_pts, v_pts, color="#1565C0", lw=2.4, label="Approximate $v_L(t)$")
    ax.axhline(1.0, color="#64748B", ls="--", lw=1.0)
    ax.axhline(0.72, color="#64748B", ls="--", lw=1.0)
    ax.axhline(0.86, color="#C62828", ls="-.", lw=1.6, label="$V_{\\mathrm{dc}} = V_p - V_{r(\\mathrm{pp})}/2$")
    ax.text(0.03, 1.015, "$V_p$", fontweight="bold"); ax.text(0.03, 0.69, "$V_{\\min}$", fontweight="bold")
    ax.annotate("", xy=(1.55, 1.0), xytext=(1.55, 0.72), arrowprops=dict(arrowstyle="<->", color="#2E7D32", lw=1.8))
    ax.text(1.60, 0.86, "$V_{r(\\mathrm{pp})}$", color="#2E7D32", fontweight="bold", va="center")
    ax.annotate("", xy=(1.90, 0.56), xytext=(1.10, 0.56), arrowprops=dict(arrowstyle="<->", color="#111827", lw=1.5))
    ax.text(1.50, 0.51, "$T_r$", ha="center", fontweight="bold")
    ax.set_xlim(0, 3.0); ax.set_ylim(0.45, 1.12)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, linestyle="--", alpha=0.4)
    ax.set_xlabel("Time $t$"); ax.set_ylabel("Voltage $v_L(t)$")
    ax.set_title("Linearized Triangular Ripple Approximation", fontweight="bold")
    ax.legend(loc="lower right", fontsize=9)
    fig.savefig("assets/Figure-4.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_4_3():
    """Figure 4.3: Diode conduction interval and repetitive current pulses iD(t)."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8.5, 5.2))
    fig.patch.set_facecolor("white")
    t = np.linspace(0, 2.5, 600)
    v_rect = np.abs(np.sin(np.pi * t))
    v_out = np.zeros_like(t)
    id_curr = np.zeros_like(t)
    vc = 0.75
    dt = t[1] - t[0]
    for i in range(len(t)):
        if v_rect[i] > vc:
            id_curr[i] = 18.0 * (v_rect[i] - vc) + 0.5
            vc = v_rect[i]
        else:
            vc = vc * np.exp(-dt / 2.2)
            id_curr[i] = 0.0
        v_out[i] = vc
    ax1.plot(t, v_rect, ":", color="#64748B", lw=1.4, label="$|v_s(t)|$")
    ax1.plot(t, v_out, color="#1565C0", lw=2.3, label="$v_L(t)$")
    ax1.set_title("Conduction Interval $\\Delta t_c$ and Repetitive Diode Current Pulses", fontweight="bold")
    ax1.set_ylabel("$v_L(t)$"); ax1.legend(loc="lower right", fontsize=8.5)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, linestyle="--", alpha=0.4)

    ax2.plot(t, id_curr, color="#C62828", lw=2.2, label="$i_D(t)$ pulses ($I_{D,\\mathrm{peak}}$)")
    ax2.axhline(0.6, color="#2E7D32", ls="--", lw=1.8, label="Steady $I_{\\mathrm{dc}}$")
    ax2.set_xlabel("Time $t$"); ax2.set_ylabel("$i_D(t)$"); ax2.legend(loc="upper right", fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, linestyle="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-4.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_4_4():
    """Figure 4.4: Passive multi-element rectifier filter topologies (choke, L-section, pi-section)."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 3.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$+$", loc="left")
        d += elm.Inductor2(loops=4).right().label("$L$")
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left()
        d += elm.Dot(open=True).label("$-$", loc="left")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Series Inductor Filter", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.Dot(open=True).label("$+$", loc="left")
        d += elm.Inductor2(loops=4).right().label("$L$")
        d.push()
        d += elm.Dot()
        d += elm.Capacitor().down().label("$C$")
        d += elm.Dot()
        d += elm.Line().left()
        d += elm.Dot(open=True).label("$-$", loc="left")
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().length(1.2)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) L-Section $LC$ Filter", fontweight="bold"); ax2.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$+$", loc="left")
        d += elm.Line().right().length(0.8)
        d.push()
        d += elm.Dot()
        d += elm.Capacitor().down().label("$C_1$")
        d += elm.Dot()
        d += elm.Line().left().length(0.8)
        d += elm.Dot(open=True).label("$-$", loc="left")
        d.pop()
        d += elm.Inductor2(loops=4).right().label("$L$ (or $R$)")
        d.push()
        d += elm.Dot()
        d += elm.Capacitor().down().label("$C_2$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().length(1.0)
        d.draw(show=False, canvas=ax3)
        ax3.set_aspect("equal")
    ax3.set_title("(c) $\\pi$-Section $CLC$ Filter", fontweight="bold"); ax3.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-4.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_4_5():
    """Figure 4.5: Half-wave and full-wave voltage doubler circuits."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$V_m\\sin\\omega t$")
        d += elm.Capacitor().right().label("$C_1$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().reverse().label("$D_1$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Diode().right().label("$D_2$")
        d.push()
        d += elm.Capacitor().down().label("$C_2$")
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$+2V_m$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Half-Wave Voltage Doubler", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += (s := elm.SourceSin().up().label("$V_m\\sin\\omega t$"))
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.Dot()
        d += elm.Diode().up().label("$D_1$")
        d += elm.Line().right().length(1.5)
        d.push()
        d += elm.Dot(open=True).label("$+$", loc="right")
        d.pop()
        d += elm.Capacitor().down().label("$C_1$", loc="bot")
        d += elm.Dot()
        d.push()
        d += elm.Line().left().tox(s.start)
        d += elm.Line().down().toy(s.start)
        d.pop()
        d += elm.Capacitor().down().label("$C_2$", loc="bot")
        d.push()
        d += elm.Dot(open=True).label("$-$", loc="right")
        d.pop()
        d += elm.Line().left().length(1.5)
        d += elm.Diode().up().label("$D_2$")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Full-Wave Voltage Doubler", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-4.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_4_6():
    """Figure 4.6: Four-stage Cockcroft-Walton diode-capacitor multiplier ladder."""
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += (s := elm.SourceSin().up().label("$V_m\\sin\\omega t$"))
        d += elm.Capacitor().right().label("$C_1$")
        d += elm.Dot().label("$V_m$", loc="top")
        d.push()
        d += elm.Capacitor().right().label("$C_3$")
        d += elm.Dot().label("$3V_m$", loc="top")
        d.pop()
        d += elm.Diode().down().label("$D_2$")
        d += elm.Dot().label("$2V_m$", loc="bot")
        d.push()
        d += elm.Diode().up().right().label("$D_3$")
        d += elm.Diode().down().right().label("$D_4$")
        d += elm.Dot().label("$4V_m$", loc="bot")
        d.pop()
        d += elm.Capacitor().left().label("$C_2$", loc="bot")
        d += elm.Ground()
        d.save("assets/Figure-4.6.png", dpi=300)


if __name__ == "__main__":
    draw_fig_4_1()
    draw_fig_4_2()
    draw_fig_4_3()
    draw_fig_4_4()
    draw_fig_4_5()
    draw_fig_4_6()
    print("Chapter 4 figures generated.")
