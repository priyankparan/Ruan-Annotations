import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_10_1():
    """Figure 10.1: Physical cross-sections and circuit symbols of enhancement NMOS and PMOS."""
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.0))
    fig.patch.set_facecolor("white")
    for row, (kind, bg, well, sub_lbl, title) in enumerate([
        ("nmos", "#FFEBEE", "#E3F2FD", "$p$-type Substrate", "(a) Enhancement NMOS Cross-Section"),
        ("pmos", "#E3F2FD", "#FFEBEE", "$n$-well / Substrate", "(b) Enhancement PMOS Cross-Section"),
    ]):
        ax = axes[row, 0]
        ax.set_xlim(0, 7); ax.set_ylim(0, 4.2); ax.axis("off")
        ax.add_patch(patches.Rectangle((0.8, 0.7), 5.4, 2.0, facecolor=bg, edgecolor="#111827", lw=1.5))
        ax.add_patch(patches.Rectangle((1.2, 2.0), 1.2, 0.7, facecolor=well, edgecolor="#111827", lw=1.3))
        ax.add_patch(patches.Rectangle((4.6, 2.0), 1.2, 0.7, facecolor=well, edgecolor="#111827", lw=1.3))
        ax.add_patch(patches.Rectangle((2.4, 2.7), 2.2, 0.3, facecolor="#CBD5E1", edgecolor="#111827", lw=1.2))
        ax.text(3.5, 3.25, "Gate ($G$) + $\\mathrm{SiO}_2$", ha="center", fontweight="bold", fontsize=8.5)
        ax.text(3.5, 1.25, sub_lbl, ha="center", fontweight="bold")
        ax.set_title(title, fontweight="bold")

        with schemdraw.Drawing(show=False) as d:
            d.config(unit=2.8, fontsize=11)
            m = elm.NFet() if kind == "nmos" else elm.PFet()
            d += m
            d += elm.Dot(open=True).at(m.gate).label("$G$", loc="left")
            d += elm.Dot(open=True).at(m.drain).label("$D$", loc="top" if kind == "nmos" else "bot")
            d += elm.Dot(open=True).at(m.source).label("$S$", loc="bot" if kind == "nmos" else "top")
            d.draw(show=False, canvas=axes[row, 1])
            axes[row, 1].set_aspect("equal")
        axes[row, 1].set_title(f"{kind.upper()} Circuit Symbol", fontweight="bold"); axes[row, 1].axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-10.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_10_2():
    """Figure 10.2: Evolution of induced n-channel profile in enhancement NMOS."""
    fig, axes = plt.subplots(1, 4, figsize=(12.5, 3.6))
    fig.patch.set_facecolor("white")
    titles = ["(a) Uniform ($V_{DS}\\ll V_{OV}$)", "(b) Tapered ($V_{DS}<V_{OV}$)",
              "(c) Pinch-Off ($V_{DS}=V_{OV}$)", "(d) Saturation ($V_{DS}>V_{OV}$)"]
    depths = [(0.55, 0.55), (0.55, 0.22), (0.55, 0.0), (0.55, 0.0)]
    ends = [4.6, 4.6, 4.6, 3.7]
    for ax, title, (d1, d2), x_end in zip(axes, titles, depths, ends):
        ax.set_xlim(0, 6); ax.set_ylim(0, 3.8); ax.axis("off")
        ax.add_patch(patches.Rectangle((0.6, 0.6), 4.8, 1.8, facecolor="#FFEBEE", edgecolor="#111827", lw=1.3))
        ax.add_patch(patches.Rectangle((0.6, 1.8), 0.9, 0.6, facecolor="#E3F2FD", edgecolor="#111827", lw=1.2))
        ax.add_patch(patches.Rectangle((4.5, 1.8), 0.9, 0.6, facecolor="#E3F2FD", edgecolor="#111827", lw=1.2))
        ax.add_patch(patches.Rectangle((1.5, 2.4), 3.0, 0.25, facecolor="#CBD5E1", edgecolor="#111827", lw=1.1))
        ax.add_patch(patches.Polygon([[1.5, 2.4], [x_end, 2.4], [x_end, 2.4 - d2], [1.5, 2.4 - d1]],
                                     closed=True, facecolor="#1565C0", alpha=0.65))
        ax.set_title(title, fontweight="bold", fontsize=9.5)
    fig.tight_layout()
    fig.savefig("assets/Figure-10.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_10_3():
    """Figure 10.3: Enhancement NMOS output and square-law transfer characteristics."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    fig.patch.set_facecolor("white")
    vds = np.linspace(0, 5.8, 250)
    k = 0.5
    for vov in [1.0, 1.8, 2.5, 3.1]:
        ax1.plot(vds, np.where(vds < vov, k * (2 * vov * vds - vds**2), k * vov**2), lw=2.1, label=f"$V_{{OV}}={vov}\\text{{ V}}$")
    vb = np.linspace(0, 3.4, 100)
    ax1.plot(vb, k * vb**2, "--", color="#111827", lw=1.6, label="$V_{DS,\\mathrm{sat}}=V_{OV}$")
    ax1.set_xlabel("$V_{DS}$ (V)"); ax1.set_ylabel("$I_D$ (mA)")
    ax1.set_title("(a) Output Characteristics", fontweight="bold"); ax1.legend(loc="lower right", fontsize=8)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    vgs = np.linspace(0, 4.2, 200)
    ax2.plot(vgs, np.where(vgs > 1.0, 0.5 * (vgs - 1.0)**2, 0), color="#1565C0", lw=2.4)
    ax2.text(1.0, -0.35, "$V_{tn}$", ha="center", fontweight="bold", color="#C62828")
    ax2.set_xlabel("$V_{GS}$ (V)"); ax2.set_ylabel("$I_D$ (mA)")
    ax2.set_title("(b) Square-Law Transfer Characteristic", fontweight="bold")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-10.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_10_4():
    """Figure 10.4: Channel-length modulation in a MOSFET (-VA = -1/lambda)."""
    fig, ax = plt.subplots(figsize=(8.0, 4.5))
    fig.patch.set_facecolor("white")
    ax.set_xlim(-6.5, 7.5); ax.set_ylim(-0.4, 5.5)
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False); ax.spines["top"].set_visible(False)
    va = 5.0
    vds_pos = np.linspace(0, 7.0, 200)
    vds_ext = np.linspace(-va, 0, 100)
    for i0, lbl in [(1.2, "$V_{GS1}$"), (2.2, "$V_{GS2}$"), (3.2, "$V_{GS3}$")]:
        vov = np.sqrt(i0)
        ic_pos = np.where(vds_pos < vov, i0*(2*vds_pos/vov - (vds_pos/vov)**2)*(1 + vds_pos/va), i0*(1 + vds_pos/va))
        ax.plot(vds_pos, ic_pos, color="#1565C0", lw=2.2)
        ax.plot(vds_ext, i0 * (1 + vds_ext / va), "--", color="#C62828", lw=1.4)
        ax.text(7.1, ic_pos[-1], lbl, va="center", fontweight="bold", color="#1565C0")
    ax.plot(-va, 0, "o", color="#C62828", ms=6)
    ax.text(-va, -0.35, "$-V_A = -1/\\lambda$", ha="center", va="top", fontweight="bold", color="#C62828")
    ax.set_title("Channel-Length Modulation ($\\lambda = 1/V_A$)", fontweight="bold")
    fig.savefig("assets/Figure-10.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_10_5():
    """Figure 10.5: Low-frequency small-signal MOSFET Hybrid-pi and T models."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$G$", loc="left")
        d += elm.Line().right().length(1.2)
        d += elm.Dot(open=True).label("$+$", loc="bot")
        d.move(dx=0, dy=-2.5)
        d += elm.Dot(open=True).label("$-$", loc="top")
        d += elm.Line().right().length(1.5)
        d.push()
        d += elm.Dot()
        d += elm.Line().down().length(0.5)
        d += elm.Dot(open=True).label("$S$", loc="bot")
        d.pop()
        d += elm.SourceControlledI().up().label("$g_m v_{gs}$")
        d += elm.Line().right().length(1.5)
        d.push()
        d += elm.Dot()
        d += elm.Resistor().down().label("$r_o$", loc="bot")
        d += elm.Line().left().length(1.5)
        d.pop()
        d += elm.Line().right().length(0.8)
        d += elm.Dot(open=True).label("$D$", loc="right")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) MOSFET Hybrid-$\\pi$ Model ($r_\\pi \\to \\infty$)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.Dot(open=True).label("$G$", loc="left")
        d += elm.Line().right().length(1.5)
        d += elm.Dot()
        d.push()
        d += elm.SourceControlledI().up().reverse().label("$g_m v_{gs}$")
        d.push()
        d += elm.Dot(open=True).label("$D$", loc="top")
        d.pop()
        d += elm.Line().right().length(1.8)
        d += elm.Resistor().down().length(5.0).label("$r_o$", loc="bot")
        d += elm.Line().left().length(1.8)
        d.pop()
        d += elm.Resistor().down().label("$1/g_m$")
        d += elm.Dot(open=True).label("$S$", loc="bot")
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) MOSFET T Model", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-10.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_10_6():
    """Figure 10.6: n-channel JFET symbol, output characteristics, and Shockley curve."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [0.9, 1.2, 1.1]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=11)
        d += (j := elm.JFetN())
        d += elm.Dot(open=True).at(j.gate).label("$G$", loc="left")
        d += elm.Dot(open=True).at(j.drain).label("$D$", loc="top")
        d += elm.Dot(open=True).at(j.source).label("$S$", loc="bot")
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) $n$-Channel JFET Symbol", fontweight="bold"); ax1.axis("off")

    vds = np.linspace(0, 7.8, 200)
    idss, vp = 8.0, -4.0
    for vgs in [0, -1, -2, -3]:
        vov = vgs - vp
        ax2.plot(vds, np.where(vds < vov, idss*(2*(1-vgs/vp)*(vds/-vp)-(vds/vp)**2), idss*(1-vgs/vp)**2), lw=2.0, label=f"$V_{{GS}}={vgs}\\text{{ V}}$")
    ax2.set_title("(b) Output Characteristics", fontweight="bold"); ax2.legend(fontsize=8)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    vgs = np.linspace(-4.0, 0, 200)
    ax3.plot(vgs, idss * (1 - vgs / vp)**2, color="#1565C0", lw=2.4)
    ax3.set_title("(c) Shockley Transfer Curve", fontweight="bold")
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False); ax3.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-10.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_10_1()
    draw_fig_10_2()
    draw_fig_10_3()
    draw_fig_10_4()
    draw_fig_10_5()
    draw_fig_10_6()
    print("Chapter 10 figures generated.")
