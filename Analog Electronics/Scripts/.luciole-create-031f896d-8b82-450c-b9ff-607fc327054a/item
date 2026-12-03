import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_21_1():
    """Figure 21.1: Positive-feedback oscillator loop block diagram."""
    fig, ax = plt.subplots(figsize=(8.8, 4.0))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.8); ax.axis("off")
    ax.add_patch(patches.Circle((2.0, 3.2), 0.35, facecolor="white", edgecolor="#111827", lw=1.8))
    ax.text(1.5, 3.4, "$+$", fontsize=11, fontweight="bold", color="#2E7D32")
    ax.text(2.15, 2.65, "$+$", fontsize=11, fontweight="bold", color="#2E7D32")
    ax.annotate("", xy=(1.65, 3.2), xytext=(0.5, 3.2), arrowprops=dict(arrowstyle="->", color="#64748B", lw=1.5))
    ax.text(0.8, 3.45, "$x_s=0$", color="#64748B")
    ax.annotate("", xy=(3.8, 3.2), xytext=(2.35, 3.2), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.add_patch(patches.FancyBboxPatch((3.8, 2.5), 2.3, 1.4, boxstyle="round,pad=0.1", facecolor="#E3F2FD", edgecolor="#1565C0", lw=1.8))
    ax.text(4.95, 3.2, "Amplifier\n$A(j\\omega)$", ha="center", va="center", fontweight="bold")
    ax.annotate("", xy=(9.2, 3.2), xytext=(6.1, 3.2), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.text(8.7, 3.45, "$x_o$", fontweight="bold")
    ax.add_patch(patches.FancyBboxPatch((3.8, 0.6), 2.3, 1.2, boxstyle="round,pad=0.1", facecolor="#E8F5E9", edgecolor="#2E7D32", lw=1.8))
    ax.text(4.95, 1.2, "Frequency-Selective\n$\\beta(j\\omega)$", ha="center", va="center", fontweight="bold")
    ax.plot([7.6, 7.6], [3.2, 1.2], color="#111827", lw=1.6)
    ax.annotate("", xy=(6.1, 1.2), xytext=(7.6, 1.2), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.plot([3.8, 2.0], [1.2, 1.2], color="#111827", lw=1.6)
    ax.annotate("", xy=(2.0, 2.85), xytext=(2.0, 1.2), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.set_title("Positive-Feedback Oscillator Loop ($x_s = 0$, $x_f = x_i$)", fontweight="bold")
    fig.savefig("assets/Figure-21.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_21_2():
    """Figure 21.2: Oscillation startup and s-plane pole migration."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.3), gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor("white")
    t = np.linspace(0, 10, 600)
    env = np.tanh(0.45 * t)
    ax1.plot(t, env * np.sin(5 * t), color="#1565C0", lw=2.0)
    ax1.plot(t, env, "--", color="#C62828", lw=1.3, label="Envelope ($|A\\beta|>1 \\to 1$)")
    ax1.plot(t, -env, "--", color="#C62828", lw=1.3)
    ax1.set_title("(a) Oscillation Startup & Clamping", fontweight="bold"); ax1.legend(loc="lower right", fontsize=8.5)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False); ax1.grid(True, ls="--", alpha=0.4)

    ax2.set_xlim(-1.5, 1.5); ax2.set_ylim(-2.0, 2.0)
    ax2.spines["left"].set_position("zero"); ax2.spines["bottom"].set_position("zero")
    ax2.spines["right"].set_visible(False); ax2.spines["top"].set_visible(False)
    ax2.axvspan(0, 1.4, color="#FFEBEE", alpha=0.35)
    ax2.plot([0.8, 0.0], [1.2, 1.2], "->", color="#C62828", lw=2.0)
    ax2.plot([0.8, 0.0], [-1.2, -1.2], "->", color="#C62828", lw=2.0)
    ax2.plot(0.8, 1.2, "x", color="#C62828", ms=8, mew=2); ax2.plot(0.8, -1.2, "x", color="#C62828", ms=8, mew=2)
    ax2.plot(0.0, 1.2, "o", color="#2E7D32", ms=7); ax2.plot(0.0, -1.2, "o", color="#2E7D32", ms=7)
    ax2.set_title("(b) $s$-Plane Pole Migration", fontweight="bold")
    fig.tight_layout()
    fig.savefig("assets/Figure-21.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_21_3():
    """Figure 21.3: Op-Amp and BJT RC Phase-Shift Oscillators."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in2).length(0.5); d += elm.Ground()
        d += elm.Line().left().at(oa.in1).length(0.6)
        d.push(); d += elm.Line().up().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_f$"); d += elm.Line().down().toy(oa.out); d.pop()
        d += elm.Capacitor().left().label("$C$"); d.push(); d += elm.Resistor().down().label("$R$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().left().label("$C$"); d.push(); d += elm.Resistor().down().label("$R$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().left().label("$C$")
        d += elm.Line().down().length(2.4); d += elm.Line().right().tox(oa.out); d += elm.Line().up().toy(oa.out)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Op-Amp RC Phase-Shift ($|A_v|\\geq 29$)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot"); d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Ground().at(q.emitter)
        d += elm.Line().left().at(q.base).length(0.5)
        d += elm.Capacitor().left().label("$C$"); d.push(); d += elm.Resistor().down().label("$R$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().left().label("$C$"); d.push(); d += elm.Resistor().down().label("$R$"); d += elm.Ground(); d.pop()
        d += elm.Capacitor().left().label("$C$")
        d += elm.Line().down().length(2.2); d += elm.Line().right().tox(q.collector); d += elm.Line().up().toy(q.collector)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) BJT CE RC Phase-Shift ($h_{fe}\\geq 44.5$)", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-21.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_21_4():
    """Figure 21.4: Op-Amp Wien Bridge oscillator and lead-lag response."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=9.5)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in1).length(0.8)
        d.push(); d += elm.Resistor().down().label("$R_1$"); d += elm.Ground(); d.pop()
        d += elm.Line().up().length(1.2); d += elm.Resistor().right().tox(oa.out).label("$R_f$")
        d += elm.Line().down().toy(oa.out); d += elm.Dot()
        d.push(); d += elm.Line().right().length(0.6); d += elm.Dot(open=True).label("$v_o$", loc="right"); d.pop()
        d += elm.Line().down().length(2.2)
        d += elm.Resistor().left().label("$R$", loc="bot")
        d += elm.Capacitor().left().label("$C$", loc="bot")
        d += elm.Line().up().toy(oa.in2); d += elm.Line().right().tox(oa.in2)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Op-Amp Wien Bridge Oscillator", fontweight="bold"); ax1.axis("off")

    u = np.logspace(-1.3, 1.3, 300)
    ax2.plot(u, 1.0 / np.sqrt(9.0 + (u - 1.0/u)**2), color="#1565C0", lw=2.4)
    ax2.axvline(1.0, color="#C62828", ls="--")
    ax2.set_xscale("log"); ax2.set_ylim(0, 0.42)
    ax2.set_xlabel("Normalized Frequency $f/f_0$"); ax2.set_ylabel("$|\\beta(jf)|$")
    ax2.set_title("(b) Wien Bridge Lead–Lag Response", fontweight="bold")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-21.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_21_5():
    """Figure 21.5: Hartley and Colpitts LC oscillators."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Ground().at(q.emitter)
        d += elm.Line().left().at(q.base).length(1.2)
        d += elm.Inductor2(loops=3).up().label("$L_1$")
        d += elm.Line().right().tox(q.collector); d += elm.Line().down().toy(q.collector)
        d.move(dx=-2.0, dy=-1.5)
        d += elm.Inductor2(loops=3).down().label("$L_2$")
        d += elm.Line().right().length(1.0); d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Hartley Oscillator ($L_1, L_2, C$)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Ground().at(q.emitter)
        d += elm.Line().left().at(q.base).length(1.2)
        d += elm.Capacitor().up().label("$C_1$")
        d += elm.Line().right().tox(q.collector); d += elm.Line().down().toy(q.collector)
        d.move(dx=-2.0, dy=-1.5)
        d += elm.Capacitor().down().label("$C_2$")
        d += elm.Line().right().length(1.0); d += elm.Ground()
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Colpitts Oscillator ($C_1, C_2, L$)", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-21.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_21_6():
    """Figure 21.6: Clapp oscillator and Pierce crystal oscillator."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Ground().at(q.emitter)
        d += elm.Line().left().at(q.base).length(1.2)
        d += elm.Inductor2(loops=3).up().label("$L$")
        d += elm.Capacitor().right().label("$C_3$")
        d += elm.Line().down().toy(q.collector)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Clapp Oscillator (Series $C_3$)", fontweight="bold"); ax1.axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=10)
        d += (oa := elm.Opamp())
        d += elm.Line().left().at(oa.in1).length(0.6)
        d.push(); d += elm.Capacitor().down().label("$C_1$"); d += elm.Ground(); d.pop()
        d += elm.Line().down().length(1.6)
        d += elm.Crystal().right().tox(oa.out).label("Crystal", loc="bot")
        d.push(); d += elm.Capacitor().down().label("$C_2$"); d += elm.Ground(); d.pop()
        d += elm.Line().up().toy(oa.out)
        d.draw(show=False, canvas=ax2)
        ax2.set_aspect("equal")
    ax2.set_title("(b) Pierce Crystal Oscillator", fontweight="bold"); ax2.axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-21.6.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_21_7():
    """Figure 21.7: Quartz crystal equivalent circuit and reactance X(omega)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.1, fontsize=10)
        d += elm.Dot(open=True)
        d += elm.Line().right().length(0.6)
        d.push()
        d += elm.Line().up().length(0.8)
        d += elm.Resistor().right().label("$R_s$")
        d += elm.Inductor2(loops=3).right().label("$L_s$")
        d += elm.Capacitor().right().label("$C_s$")
        d += elm.Line().down().length(0.8)
        d.pop()
        d += elm.Line().down().length(0.8)
        d += elm.Capacitor().right().length(6.3).label("$C_p$", loc="bot")
        d += elm.Line().up().length(0.8)
        d += elm.Line().right().length(0.6)
        d += elm.Dot(open=True)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Quartz Crystal Equivalent Circuit", fontweight="bold"); ax1.axis("off")

    w = np.linspace(0.82, 1.38, 500)
    ws, wp = 1.0, 1.15
    x = -(w**2 - ws**2) / (w * (w**2 - wp**2 + 1e-4))
    x = np.where(np.abs(x) > 4.8, np.nan, x)
    ax2.plot(w, x, color="#1565C0", lw=2.3)
    ax2.axhline(0, color="#111827", lw=1.0)
    ax2.axvspan(ws, wp, color="#E8F5E9", alpha=0.5)
    ax2.set_title("(b) Crystal Reactance ($f_s < f < f_p$ Inductive)", fontweight="bold")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig("assets/Figure-21.7.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_21_1()
    draw_fig_21_2()
    draw_fig_21_3()
    draw_fig_21_4()
    draw_fig_21_5()
    draw_fig_21_6()
    draw_fig_21_7()
    print("Chapter 21 figures generated.")
