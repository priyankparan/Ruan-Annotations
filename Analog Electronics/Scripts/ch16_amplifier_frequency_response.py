import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_16_1():
    """Figure 16.1: Asymptotic Bode magnitude and phase plots of an AC amplifier."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9.5, 5.8))
    fig.patch.set_facecolor("white")
    f = np.logspace(0, 7, 500)
    fl, fh = 100.0, 1e5
    h = (1j * f / fl) / ((1 + 1j * f / fl) * (1 + 1j * f / fh))
    mag = 20 * np.log10(np.abs(h)) + 40
    phase = np.angle(h, deg=True)
    ax1.plot(f, mag, color="#1565C0", lw=2.4, label="Actual Response")
    ax1.plot([1, fl, fh, 1e7], [0, 40, 40, 0], "--", color="#C62828", lw=1.6, label="Asymptote ($\\pm 20\\text{ dB/dec}$)")
    ax1.set_xscale("log"); ax1.set_ylim(0, 48); ax1.set_ylabel("Magnitude $|A_v|$ (dB)")
    ax1.set_title("Asymptotic Bode Magnitude & Phase Plots", fontweight="bold")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)
    ax1.legend(loc="lower center", fontsize=8.5)

    ax2.plot(f, phase, color="#6A1B9A", lw=2.3)
    ax2.set_xscale("log"); ax2.set_ylim(-100, 100); ax2.set_yticks([-90, -45, 0, 45, 90])
    ax2.set_xlabel("Frequency $f$ (Hz)"); ax2.set_ylabel("Phase ($^\\circ$)")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-16.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_16_2():
    """Figure 16.2: Low-frequency CE equivalent circuit with CC1, CE, CC2."""
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.SourceSin().up().label("$v_s$")
        d += elm.Resistor().right().label("$R_s$")
        d += elm.Capacitor().right().label("$C_{C1}$")
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_B$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$r_\\pi$")
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_E$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2); d += elm.Capacitor().down().label("$C_E$", loc="bot"); d += elm.Ground()
        d.move(dx=1.2, dy=4.4)
        d += elm.SourceControlledI().down().label("$g_m v_\\pi$")
        d += elm.Ground()
        d.move(dx=0, dy=2.2)
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$R_C$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().right().label("$C_{C2}$")
        d += elm.Resistor().down().label("$R_L$", loc="bot"); d += elm.Ground()
        d.save("assets/Figure-16.2.png", dpi=300)


def draw_fig_16_3():
    """Figure 16.3: High-frequency Hybrid-pi models for BJT and MOSFET."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$B$", loc="left")
        d += elm.Resistor().right().label("$r_x$")
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$r_\\pi$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Capacitor().down().label("$C_\\pi$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().right().label("$C_\\mu$")
        d.push(); d += elm.Dot(); d += elm.SourceControlledI().down().label("$g_m v_\\pi$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$r_o$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$C$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) High-Frequency BJT Hybrid-$\\pi$ Model", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.Dot(open=True).label("$G$", loc="left")
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Capacitor().down().label("$C_{gs}$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().right().label("$C_{gd}$")
        d.push(); d += elm.Dot(); d += elm.SourceControlledI().down().label("$g_m v_{gs}$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Resistor().down().label("$r_o$"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.2)
        d.push(); d += elm.Dot(); d += elm.Capacitor().down().label("$C_{db}$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$D$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) High-Frequency MOSFET Model", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-16.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_16_4():
    """Figure 16.4: Miller's Theorem transformation."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.3))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$1\\,(v_1)$", loc="left")
        d += elm.Capacitor().right().label("$C_f$")
        d += elm.Dot(open=True).label("$2\\,(v_2 = A_v v_1)$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Floating Feedback Capacitance $C_f$", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.Dot(open=True).label("$1$", loc="left")
        d += elm.Line().right().length(0.8)
        d += elm.Capacitor().down().label("$C_{M,\\mathrm{in}} = C_f(1-A_v)$", loc="bot")
        d += elm.Ground()
        d.move(dx=3.5, dy=2.4)
        d += elm.Dot(open=True).label("$2$", loc="left")
        d += elm.Line().right().length(0.8)
        d += elm.Capacitor().down().label("$C_{M,\\mathrm{out}} = C_f(1-1/A_v)$", loc="bot")
        d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Decoupled Miller Capacitances", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-16.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_16_5():
    """Figure 16.5: Bandwidth shrinkage in n cascaded identical single-pole stages."""
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    fig.patch.set_facecolor("white")
    f = np.logspace(1, 7, 400)
    fl, fh = 200.0, 5e4
    h1 = (1j * f / fl) / ((1 + 1j * f / fl) * (1 + 1j * f / fh))
    for n, col in [(1, "#1565C0"), (2, "#2E7D32"), (3, "#EF6C00"), (4, "#C62828")]:
        ax.plot(f, np.clip(20 * np.log10(np.abs(h1)**n) + 20 * n, 0, 88), color=col, lw=2.2, label=f"$n = {n}$ stage(s)")
    ax.set_xscale("log"); ax.set_ylim(0, 90)
    ax.set_xlabel("Frequency $f$ (Hz)"); ax.set_ylabel("Gain Magnitude (dB)")
    ax.set_title("Bandwidth Shrinkage in $n$ Cascaded Identical Stages", fontweight="bold")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    ax.legend(loc="upper right", fontsize=9)
    fig.savefig("assets/Figure-16.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_16_1()
    draw_fig_16_2()
    draw_fig_16_3()
    draw_fig_16_4()
    draw_fig_16_5()
    print("Chapter 16 figures generated.")
