import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_6_1():
    """Figure 6.1: Unbiased positive clamper schematic, charging state, and output waveform."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.0), gridspec_kw={"width_ratios": [1.0, 0.9, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Capacitor().right().label("$C$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().reverse().label("$D$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$R$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left().length(1.0)
        d.pop()
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Positive Clamper Schematic", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.3, fontsize=10)
        d += elm.SourceV().down().label("$V_m$")
        d += elm.Line().right().length(2.0)
        d += elm.Line().up().label("$D$ ON")
        d += elm.Capacitor().left().label("$v_C = V_m$")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Charging at $v_{\\mathrm{in}} = -V_m$", fontweight="bold"); ax2.axis("off")

    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)
    ax3.plot(th, vin, ":", color="#64748B", lw=1.5, label="$v_{\\mathrm{in}}$")
    ax3.plot(th, vin + 1.0, color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}} = v_{\\mathrm{in}} + V_m$")
    ax3.set_xticks([0, np.pi, 2*np.pi]); ax3.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    ax3.set_yticks([-1, 0, 1, 2]); ax3.set_yticklabels(["$-V_m$", "0", "$V_m$", "$2V_m$"])
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False); ax3.grid(True, ls="--", alpha=0.4)
    ax3.set_title("(c) Shifted Output", fontweight="bold"); ax3.legend(loc="upper right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-6.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_6_2():
    """Figure 6.2: Unbiased negative clamper schematic and output waveform."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.0, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Capacitor().right().label("$C$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().label("$D$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$R$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left().length(1.0)
        d.pop()
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Unbiased Negative Clamper", fontweight="bold"); ax1.axis("off")

    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)
    ax2.plot(th, vin, ":", color="#64748B", lw=1.5, label="$v_{\\mathrm{in}}$")
    ax2.plot(th, vin - 1.0, color="#C62828", lw=2.4, label="$v_{\\mathrm{out}} = v_{\\mathrm{in}} - V_m$")
    ax2.set_xticks([0, np.pi, 2*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    ax2.set_yticks([-2, -1, 0, 1]); ax2.set_yticklabels(["$-2V_m$", "$-V_m$", "0", "$V_m$"])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    ax2.set_title("(b) Output Pinned at $0\\text{ V}$ Peak", fontweight="bold"); ax2.legend(loc="upper right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-6.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_6_3():
    """Figure 6.3: Biased positive and negative clamper circuits and waveforms."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.5), gridspec_kw={"width_ratios": [1, 1.2]})
    fig.patch.set_facecolor("white")
    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)
    vb = 0.4

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Capacitor().right().label("$C$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().reverse().label("$D$")
        d += elm.SourceV().down().reverse().label("$V_B$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Resistor().down().length(4.4).label("$R$", loc="bot")
        d += elm.Line().left().length(1.0)
        d.draw(show=False, canvas=axes[0, 0])
        axes[0, 0].set_aspect("equal")
    axes[0, 0].set_title("(a) Positive Clamper Biased at $+V_B$", fontweight="bold"); axes[0, 0].axis("off")
    axes[0, 1].plot(th, vin, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[0, 1].plot(th, vin + 1.0 + vb, color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}}$")
    axes[0, 1].axhline(vb, color="#2E7D32", ls="--"); axes[0, 1].legend(loc="upper right", fontsize=8.5)
    axes[0, 1].spines["top"].set_visible(False); axes[0, 1].spines["right"].set_visible(False); axes[0, 1].grid(True, ls="--", alpha=0.4)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Capacitor().right().label("$C$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().label("$D$")
        d += elm.SourceV().down().label("$V_B$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Resistor().down().length(4.4).label("$R$", loc="bot")
        d += elm.Line().left().length(1.0)
        d.draw(show=False, canvas=axes[1, 0])
        axes[1, 0].set_aspect("equal")
    axes[1, 0].set_title("(b) Negative Clamper Biased at $-V_B$", fontweight="bold"); axes[1, 0].axis("off")
    axes[1, 1].plot(th, vin, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[1, 1].plot(th, vin - 1.0 - vb, color="#C62828", lw=2.4, label="$v_{\\mathrm{out}}$")
    axes[1, 1].axhline(-vb, color="#2E7D32", ls="--"); axes[1, 1].legend(loc="upper right", fontsize=8.5)
    axes[1, 1].spines["top"].set_visible(False); axes[1, 1].spines["right"].set_visible(False); axes[1, 1].grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-6.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_6_4():
    """Figure 6.4: Effect of discharge time constant RC on clamper output fidelity."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))
    fig.patch.set_facecolor("white")
    t = np.linspace(0, 2, 500)
    sq_ideal = np.where((t % 1.0) < 0.5, 2.0, 0.0)
    ax1.plot(t, sq_ideal, color="#1565C0", lw=2.4)
    ax1.set_title("(a) Ideal Flat-Top Clamping ($RC \\geq 5T$)", fontweight="bold")
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    v_droop = np.where((t % 1.0) < 0.5, 2.0 * np.exp(-(t % 1.0) / 0.8),
                       (2.0 * np.exp(-0.5 / 0.8) - 2.0) * np.exp(-((t % 1.0) - 0.5) / 0.12))
    ax2.plot(t, v_droop, color="#C62828", lw=2.4)
    ax2.set_title("(b) Exponential Droop / Tilt ($RC$ Too Small)", fontweight="bold")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-6.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_6_5():
    """Figure 6.5: Single Zener clamper and Zener + standard diode clamper."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Capacitor().right().label("$C$")
        d.push()
        d += elm.Dot()
        d += elm.Zener().down().reverse().label("$Z$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Resistor().down().label("$R$", loc="bot")
        d += elm.Line().left().length(1.0)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Single Zener Clamper", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Capacitor().right().label("$C$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().label("$D$")
        d += elm.Zener().down().reverse().label("$Z$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.0)
        d += elm.Resistor().down().length(4.2).label("$R$", loc="bot")
        d += elm.Line().left().length(1.0)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Pure One-Sided Zener + Diode Clamper", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-6.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_6_6():
    """Figure 6.6: Clamper response to non-sinusoidal square and triangular waves."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3))
    fig.patch.set_facecolor("white")
    t = np.linspace(0, 2, 500)
    sq_in = np.where((t % 1.0) < 0.35, 1.0, -1.0)
    ax1.plot(t, sq_in, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    ax1.plot(t, sq_in - 1.0, color="#C62828", lw=2.4, label="$v_{\\mathrm{out}}$")
    ax1.set_title("(a) Square Wave + Negative Clamper", fontweight="bold"); ax1.legend(loc="lower right", fontsize=8.5)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    tri_in = 2 * np.abs(2 * (t - np.floor(t + 0.5))) - 1
    ax2.plot(t, tri_in, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    ax2.plot(t, tri_in + 1.4, color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}}$")
    ax2.axhline(0.4, color="#2E7D32", ls="--")
    ax2.set_title("(b) Triangular Wave + Positive Clamper ($+V_B$)", fontweight="bold"); ax2.legend(loc="upper right", fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-6.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_6_1()
    draw_fig_6_2()
    draw_fig_6_3()
    draw_fig_6_4()
    draw_fig_6_5()
    draw_fig_6_6()
    print("Chapter 6 figures generated.")
