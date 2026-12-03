import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_5_1():
    """Figure 5.1: Unbiased series clipper circuits (positive and negative)."""
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.2), gridspec_kw={"width_ratios": [1, 1.2]})
    fig.patch.set_facecolor("white")
    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Diode().right().reverse().label("$D$")
        d += elm.Line().right().length(0.8)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$R$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=axes[0, 0])
        axes[0, 0].set_aspect("equal")
    axes[0, 0].set_title("(a) Series Positive Clipper", fontweight="bold"); axes[0, 0].axis("off")
    axes[0, 1].plot(th, vin, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[0, 1].plot(th, np.minimum(0, vin), color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}}$")
    axes[0, 1].set_xticks([0, np.pi, 2*np.pi]); axes[0, 1].set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    axes[0, 1].spines["top"].set_visible(False); axes[0, 1].spines["right"].set_visible(False); axes[0, 1].grid(True, ls="--", alpha=0.4)
    axes[0, 1].legend(loc="upper right", fontsize=8.5)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Diode().right().label("$D$")
        d += elm.Line().right().length(0.8)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$R$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=axes[1, 0])
        axes[1, 0].set_aspect("equal")
    axes[1, 0].set_title("(b) Series Negative Clipper", fontweight="bold"); axes[1, 0].axis("off")
    axes[1, 1].plot(th, vin, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[1, 1].plot(th, np.maximum(0, vin), color="#C62828", lw=2.4, label="$v_{\\mathrm{out}}$")
    axes[1, 1].set_xticks([0, np.pi, 2*np.pi]); axes[1, 1].set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    axes[1, 1].spines["top"].set_visible(False); axes[1, 1].spines["right"].set_visible(False); axes[1, 1].grid(True, ls="--", alpha=0.4)
    axes[1, 1].legend(loc="lower right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-5.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_5_2():
    """Figure 5.2: Unbiased shunt clipper circuits (positive and negative)."""
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.2), gridspec_kw={"width_ratios": [1, 1.2]})
    fig.patch.set_facecolor("white")
    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().label("$D$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=axes[0, 0])
        axes[0, 0].set_aspect("equal")
    axes[0, 0].set_title("(a) Shunt Positive Clipper", fontweight="bold"); axes[0, 0].axis("off")
    axes[0, 1].plot(th, vin, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[0, 1].plot(th, np.minimum(0, vin), color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}}$")
    axes[0, 1].set_xticks([0, np.pi, 2*np.pi]); axes[0, 1].set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    axes[0, 1].spines["top"].set_visible(False); axes[0, 1].spines["right"].set_visible(False); axes[0, 1].grid(True, ls="--", alpha=0.4)
    axes[0, 1].legend(loc="upper right", fontsize=8.5)

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().reverse().label("$D$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=axes[1, 0])
        axes[1, 0].set_aspect("equal")
    axes[1, 0].set_title("(b) Shunt Negative Clipper", fontweight="bold"); axes[1, 0].axis("off")
    axes[1, 1].plot(th, vin, ":", color="#64748B", label="$v_{\\mathrm{in}}$")
    axes[1, 1].plot(th, np.maximum(0, vin), color="#C62828", lw=2.4, label="$v_{\\mathrm{out}}$")
    axes[1, 1].set_xticks([0, np.pi, 2*np.pi]); axes[1, 1].set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    axes[1, 1].spines["top"].set_visible(False); axes[1, 1].spines["right"].set_visible(False); axes[1, 1].grid(True, ls="--", alpha=0.4)
    axes[1, 1].legend(loc="lower right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-5.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_5_3():
    """Figure 5.3: Biased shunt clipper configurations and waveforms."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 7.5))
    fig.patch.set_facecolor("white")
    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)
    vb = 0.45
    configs = [
        ("(a) Positive Clipper Biased at $+V_B$", np.minimum(vin, vb), "$+V_B$", vb),
        ("(b) Positive Clipper Biased at $-V_B$", np.minimum(vin, -vb), "$-V_B$", -vb),
        ("(c) Negative Clipper Biased at $-V_B$", np.maximum(vin, -vb), "$-V_B$", -vb),
        ("(d) Negative Clipper Biased at $+V_B$", np.maximum(vin, vb), "$+V_B$", vb),
    ]
    for ax, (title, vout, lbl, lvl) in zip(axes.flat, configs):
        ax.plot(th, vin, ":", color="#64748B", lw=1.4, label="$v_{\\mathrm{in}}$")
        ax.plot(th, vout, color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}}$")
        ax.axhline(lvl, color="#C62828", ls="--", lw=1.2)
        ax.text(0.12, lvl + (0.08 if lvl >= 0 else -0.15), lbl, color="#C62828", fontweight="bold")
        ax.set_xticks([0, np.pi, 2*np.pi]); ax.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
        ax.set_ylim(-1.25, 1.25)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
        ax.set_title(title, fontweight="bold"); ax.legend(loc="upper right", fontsize=8)
    fig.tight_layout()
    fig.savefig("assets/Figure-5.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_5_4():
    """Figure 5.4: Double-ended parallel clipper schematic and two-level clipped waveform."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1.05, 1.25]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().label("$D_1$")
        d += elm.SourceV().down().reverse().label("$V_{B1}$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.6)
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().reverse().label("$D_2$", loc="bot")
        d += elm.SourceV().down().label("$V_{B2}$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left().length(1.6)
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Double-Ended Parallel Clipper", fontweight="bold"); ax1.axis("off")

    th = np.linspace(0, 2 * np.pi, 300)
    vin = np.sin(th)
    ax2.plot(th, vin, ":", color="#64748B", lw=1.4, label="$v_{\\mathrm{in}}$")
    ax2.plot(th, np.clip(vin, -0.45, 0.6), color="#1565C0", lw=2.5, label="$v_{\\mathrm{out}}$")
    ax2.axhline(0.6, color="#C62828", ls="--", lw=1.1); ax2.axhline(-0.45, color="#2E7D32", ls="--", lw=1.1)
    ax2.text(0.15, 0.66, "$+V_{B1}$", color="#C62828", fontweight="bold")
    ax2.text(0.15, -0.62, "$-V_{B2}$", color="#2E7D32", fontweight="bold")
    ax2.set_xticks([0, np.pi, 2*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    ax2.set_ylim(-1.25, 1.25)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    ax2.set_title("(b) Two-Level Clipped Waveform", fontweight="bold"); ax2.legend(loc="upper right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-5.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_5_5():
    """Figure 5.5: Single shunt Zener clipper and back-to-back Zener clipper."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R$")
        d.push()
        d += elm.Dot()
        d += elm.Zener().down().reverse().label("$Z$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Single Shunt Zener Clipper", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=10)
        d += elm.SourceSin().up().label("$v_{\\mathrm{in}}$")
        d += elm.Resistor().right().label("$R$")
        d.push()
        d += elm.Dot()
        d += elm.Zener().down().label("$Z_1$", loc="bot")
        d += elm.Zener().down().reverse().label("$Z_2$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$v_{\\mathrm{out}}$", loc="right")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Back-to-Back Zener Clipper", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-5.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_5_6():
    """Figure 5.6: Voltage transfer characteristic (VTC) and waveform projection."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    fig.patch.set_facecolor("white")

    ax1.set_xlim(-2.0, 2.0); ax1.set_ylim(-1.5, 1.5)
    ax1.spines["left"].set_position("zero"); ax1.spines["bottom"].set_position("zero")
    ax1.spines["right"].set_visible(False); ax1.spines["top"].set_visible(False)
    x = np.linspace(-1.8, 1.8, 300)
    ax1.plot(x, np.clip(x, -0.7, 0.9), color="#1565C0", lw=2.5)
    ax1.text(0.15, 0.95, "$+V_{L1}$", color="#C62828", fontweight="bold")
    ax1.text(-0.55, -0.85, "$-V_{L2}$", color="#2E7D32", fontweight="bold")
    ax1.set_title("(a) Voltage Transfer Characteristic (VTC)", fontweight="bold")

    th = np.linspace(0, 2 * np.pi, 300)
    vin = 1.3 * np.sin(th)
    ax2.plot(th, vin, ":", color="#64748B", lw=1.4, label="$v_{\\mathrm{in}}$")
    ax2.plot(th, np.clip(vin, -0.7, 0.9), color="#1565C0", lw=2.5, label="$v_{\\mathrm{out}}$")
    ax2.axhline(0.9, color="#C62828", ls="--", lw=1.1); ax2.axhline(-0.7, color="#2E7D32", ls="--", lw=1.1)
    ax2.set_xticks([0, np.pi, 2*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    ax2.set_title("(b) Projected Output Waveform", fontweight="bold"); ax2.legend(loc="upper right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-5.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_5_7():
    """Figure 5.7: Double-ended clipper responses to square and triangular waves."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3))
    fig.patch.set_facecolor("white")
    t = np.linspace(0, 2, 500)

    sq_in = np.where((t % 1.0) < 0.5, 1.0, -1.0)
    ax1.plot(t, sq_in, ":", color="#64748B", lw=1.5, label="$v_{\\mathrm{in}}$ ($\\pm V_m$)")
    ax1.plot(t, np.clip(sq_in, -0.5, 0.7), color="#1565C0", lw=2.4, label="$v_{\\mathrm{out}}$")
    ax1.set_title("(a) Square-Wave Input Response", fontweight="bold"); ax1.legend(loc="upper right", fontsize=8.5)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    tri_in = 2 * np.abs(2 * (t - np.floor(t + 0.5))) - 1
    ax2.plot(t, tri_in, ":", color="#64748B", lw=1.5, label="$v_{\\mathrm{in}}$")
    ax2.plot(t, np.clip(tri_in, -0.5, 0.7), color="#C62828", lw=2.4, label="$v_{\\mathrm{out}}$ (Trapezoidal)")
    ax2.set_title("(b) Triangular-Wave Input Response", fontweight="bold"); ax2.legend(loc="upper right", fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-5.7.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_5_1()
    draw_fig_5_2()
    draw_fig_5_3()
    draw_fig_5_4()
    draw_fig_5_5()
    draw_fig_5_6()
    draw_fig_5_7()
    print("Chapter 5 figures generated.")
