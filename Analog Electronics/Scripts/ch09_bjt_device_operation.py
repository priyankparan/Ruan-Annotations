import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_9_1():
    """Figure 9.1: BJT physical cross-sections and IEEE circuit symbols (NPN & PNP)."""
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.0))
    fig.patch.set_facecolor("white")

    for row, (kind, c1, c2, lbls, title) in enumerate([
        ("npn", "#E3F2FD", "#FFEBEE", ("$n^+$\n(Emitter)", "$p$\n(Base)", "$n$\n(Collector)"), "(a) NPN Physical Cross-Section"),
        ("pnp", "#FFEBEE", "#E3F2FD", ("$p^+$\n(Emitter)", "$n$\n(Base)", "$p$\n(Collector)"), "(b) PNP Physical Cross-Section"),
    ]):
        ax = axes[row, 0]
        ax.set_xlim(0, 7); ax.set_ylim(0, 4); ax.axis("off")
        ax.add_patch(patches.Rectangle((0.8, 1.0), 1.6, 2.0, facecolor=c1, edgecolor="#111827", lw=1.5))
        ax.add_patch(patches.Rectangle((2.4, 1.0), 1.2, 2.0, facecolor=c2, edgecolor="#111827", lw=1.5))
        ax.add_patch(patches.Rectangle((3.6, 1.0), 2.4, 2.0, facecolor=c1, edgecolor="#111827", lw=1.5))
        ax.text(1.6, 2.0, lbls[0], ha="center", va="center", fontweight="bold")
        ax.text(3.0, 2.0, lbls[1], ha="center", va="center", fontweight="bold")
        ax.text(4.8, 2.0, lbls[2], ha="center", va="center", fontweight="bold")
        ax.plot([0.3, 0.8], [2.0, 2.0], color="#111827"); ax.text(0.2, 2.0, "$E$", ha="right", fontweight="bold")
        ax.plot([3.0, 3.0], [3.0, 3.6], color="#111827"); ax.text(3.0, 3.7, "$B$", ha="center", fontweight="bold")
        ax.plot([6.0, 6.5], [2.0, 2.0], color="#111827"); ax.text(6.6, 2.0, "$C$", ha="left", fontweight="bold")
        ax.set_title(title, fontweight="bold")

        with schemdraw.Drawing(show=False) as d:
            d.config(unit=2.8, fontsize=11)
            q = elm.BjtNpn(circle=True) if kind == "npn" else elm.BjtPnp(circle=True)
            d += q
            d += elm.Dot(open=True).at(q.base).label("$B$", loc="left")
            d += elm.Dot(open=True).at(q.collector).label("$C$", loc="top")
            d += elm.Dot(open=True).at(q.emitter).label("$E$", loc="bot")
            d.draw(show=False, canvas=axes[row, 1])
            axes[row, 1].set_aspect("equal")
        axes[row, 1].set_title(f"{kind.upper()} Circuit Symbol", fontweight="bold"); axes[row, 1].axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-9.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_9_2():
    """Figure 9.2: Internal carrier flow and terminal currents in forward-active NPN BJT."""
    fig, ax = plt.subplots(figsize=(8.5, 4.5))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 9); ax.set_ylim(0, 5); ax.axis("off")
    ax.add_patch(patches.Rectangle((1.5, 1.4), 2.0, 2.2, facecolor="#E3F2FD", edgecolor="#111827", lw=1.6))
    ax.add_patch(patches.Rectangle((3.5, 1.4), 1.4, 2.2, facecolor="#FFEBEE", edgecolor="#111827", lw=1.6))
    ax.add_patch(patches.Rectangle((4.9, 1.4), 2.6, 2.2, facecolor="#E3F2FD", edgecolor="#111827", lw=1.6))
    ax.text(2.5, 3.3, "$n^+$ (E)", ha="center", fontweight="bold")
    ax.text(4.2, 3.3, "$p$ (B)", ha="center", fontweight="bold")
    ax.text(6.2, 3.3, "$n$ (C)", ha="center", fontweight="bold")
    ax.annotate("", xy=(7.0, 2.4), xytext=(1.9, 2.4), arrowprops=dict(arrowstyle="->", color="#1565C0", lw=2.4))
    ax.text(4.2, 2.65, "$I_{nE} \\to I_{nC}$ (electrons)", ha="center", fontweight="bold", color="#1565C0")
    ax.annotate("", xy=(2.0, 1.8), xytext=(3.9, 1.8), arrowprops=dict(arrowstyle="->", color="#C62828", lw=1.8))
    ax.text(2.9, 1.52, "$I_{pE}$", ha="center", fontweight="bold", color="#C62828")
    ax.annotate("", xy=(4.2, 0.5), xytext=(4.2, 1.4), arrowprops=dict(arrowstyle="<-", color="#2E7D32", lw=2.0))
    ax.text(4.2, 0.25, "$I_B = I_{pE} + I_{B,\\mathrm{rec}} - I_{CBO}$", ha="center", fontweight="bold", color="#2E7D32")
    ax.text(4.5, 4.2, "$I_E = I_C + I_B$", ha="center", fontsize=11, fontweight="bold")
    ax.set_title("Internal Carrier Flow & Terminal Currents in Forward-Active NPN BJT", fontweight="bold")
    fig.savefig("assets/Figure-9.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_9_3():
    """Figure 9.3: Static CB and CE characteristic curves for an NPN BJT."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.2))
    fig.patch.set_facecolor("white")
    v = np.linspace(0, 0.9, 150)
    axes[0, 0].plot(v, np.clip(0.02 * (np.exp(9 * v) - 1), 0, 9.8), color="#1565C0", lw=2.2, label="$V_{CB}=1\\text{ V}$")
    axes[0, 0].plot(v, np.clip(0.03 * (np.exp(9 * v) - 1), 0, 9.8), "--", color="#C62828", lw=2.0, label="$V_{CB}=10\\text{ V}$")
    axes[0, 0].set_title("(a) CB Input ($I_E$ vs $V_{EB}$)", fontweight="bold"); axes[0, 0].legend(fontsize=8.5)

    vcb = np.linspace(-0.7, 9.5, 200)
    for ie in [2, 4, 6, 8]:
        axes[0, 1].plot(vcb, np.maximum(0, ie * (1 - np.exp(-(vcb + 0.7) / 0.12))), lw=2.0, label=f"$I_E={ie}\\text{{ mA}}$")
    axes[0, 1].set_title("CB Output ($I_C$ vs $V_{CB}$)", fontweight="bold"); axes[0, 1].legend(fontsize=7.5, ncol=2)

    axes[1, 0].plot(v, np.clip(0.2 * (np.exp(9 * v) - 1), 0, 98), color="#1565C0", lw=2.2)
    axes[1, 0].set_title("(b) CE Input ($I_B$ vs $V_{BE}$)", fontweight="bold")

    vce = np.linspace(0, 11.5, 200)
    for ib in [1, 3, 5, 7]:
        axes[1, 1].plot(vce, ib * (1 - np.exp(-vce / 0.25)) * (1 + 0.015 * vce), lw=2.0)
    axes[1, 1].axvspan(0, 0.4, color="#FFEBEE", alpha=0.6)
    axes[1, 1].set_title("CE Output ($I_C$ vs $V_{CE}$)", fontweight="bold")
    for ax in axes.flat:
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-9.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_9_4():
    """Figure 9.4: Early effect (base-width modulation) and Early voltage -VA."""
    fig, ax = plt.subplots(figsize=(8.0, 4.5))
    fig.patch.set_facecolor("white")
    ax.set_xlim(-6.5, 7.5); ax.set_ylim(-0.4, 5.5)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False); ax.spines["top"].set_visible(False)
    va = 5.0
    vce_pos = np.linspace(0, 7.0, 200)
    vce_ext = np.linspace(-va, 0, 100)
    for i0, lbl in [(1.2, "$I_{B1}$"), (2.2, "$I_{B2}$"), (3.2, "$I_{B3}$")]:
        ic_pos = i0 * (1 - np.exp(-vce_pos / 0.2)) * (1 + vce_pos / va)
        ax.plot(vce_pos, ic_pos, color="#1565C0", lw=2.2)
        ax.plot(vce_ext, i0 * (1 + vce_ext / va), "--", color="#C62828", lw=1.4)
        ax.text(7.1, ic_pos[-1], lbl, va="center", fontweight="bold", color="#1565C0")
    ax.plot(-va, 0, "o", color="#C62828", ms=6)
    ax.text(-va, -0.35, "$-V_A$", ha="center", va="top", fontweight="bold", color="#C62828")
    ax.set_title("Early Effect (Base-Width Modulation) & Early Voltage $-V_A$", fontweight="bold")
    fig.savefig("assets/Figure-9.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_9_5():
    """Figure 9.5: Low-frequency small-signal BJT Hybrid-pi and T models."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$B$", loc="left")
        d += elm.Line().right().length(1.2)
        d.push()
        d += elm.Resistor().down().label("$r_\\pi$")
        d += elm.Dot()
        d.push()
        d += elm.Line().down().length(0.5)
        d += elm.Dot(open=True).label("$E$", loc="bot")
        d.pop()
        d += elm.Line().right().length(2.0)
        d.push()
        d += elm.SourceControlledI().up().reverse().label("$g_m v_\\pi$")
        d += elm.Line().right().length(1.5)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$r_o$", loc="bot")
        d += elm.Line().left().length(1.5)
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$C$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Hybrid-$\\pi$ Small-Signal Model", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$B$", loc="left")
        d += elm.Line().right().length(1.5)
        d += elm.Dot()
        d.push()
        d += elm.SourceControlledI().up().reverse().label("$g_m v_\\pi$")
        d.push()
        d += elm.Dot(open=True).label("$C$", loc="top")
        d.pop()
        d += elm.Line().right().length(1.8)
        d += elm.Resistor().down().length(5.0).label("$r_o$", loc="bot")
        d += elm.Line().left().length(1.8)
        d.pop()
        d += elm.Resistor().down().label("$r_e$")
        d += elm.Dot(open=True).label("$E$", loc="bot")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Small-Signal T Model", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-9.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_9_6():
    """Figure 9.6: Two-port Common-Emitter h-parameter small-signal model."""
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=10)
        d += elm.Dot(open=True).label("$B$", loc="left")
        d += elm.Resistor().right().label("$h_{ie}$")
        d += elm.SourceControlledV().down().label("$h_{re} v_{ce}$", loc="bot")
        d += elm.Line().left()
        d += elm.Dot(open=True).label("$E$", loc="left")
        d.move(dx=4.5, dy=0)
        d += elm.Dot(open=True).label("$E$", loc="left")
        d += elm.Line().right().length(1.0)
        d.push()
        d += elm.SourceControlledI().up().reverse().label("$h_{fe} i_b$")
        d += elm.Line().right().length(1.6)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$1/h_{oe}$", loc="bot")
        d += elm.Dot()
        d += elm.Line().left().length(1.6)
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$C$", loc="right")
        d.pop()
        d += elm.Line().right().length(2.4)
        d += elm.Dot(open=True).label("$E$", loc="right")
        d.save("assets/Figure-9.6.png", dpi=300)


if __name__ == "__main__":
    draw_fig_9_1()
    draw_fig_9_2()
    draw_fig_9_3()
    draw_fig_9_4()
    draw_fig_9_5()
    draw_fig_9_6()
    print("Chapter 9 figures generated.")
