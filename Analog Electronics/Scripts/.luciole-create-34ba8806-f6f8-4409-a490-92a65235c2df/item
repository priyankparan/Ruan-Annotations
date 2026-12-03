import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_17_1():
    """Figure 17.1: Ideal unilateral negative-feedback block diagram."""
    fig, ax = plt.subplots(figsize=(9.0, 4.2))
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    ax.add_patch(patches.Circle((2.0, 3.4), 0.35, facecolor="white", edgecolor="#111827", lw=1.8))
    ax.text(1.5, 3.6, "$+$", fontsize=11, fontweight="bold", color="#2E7D32")
    ax.text(2.15, 2.85, "$-$", fontsize=12, fontweight="bold", color="#C62828")
    ax.annotate("", xy=(1.65, 3.4), xytext=(0.4, 3.4), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.text(0.8, 3.65, "$x_s$", fontsize=11, fontweight="bold")
    ax.annotate("", xy=(3.8, 3.4), xytext=(2.35, 3.4), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.text(3.05, 3.65, "$x_i = x_s - x_f$", ha="center", fontweight="bold", color="#1565C0")
    ax.add_patch(patches.FancyBboxPatch((3.8, 2.7), 2.2, 1.4, boxstyle="round,pad=0.1", facecolor="#E3F2FD", edgecolor="#1565C0", lw=1.8))
    ax.text(4.9, 3.4, "Open-Loop\nAmplifier $A$", ha="center", va="center", fontweight="bold")
    ax.annotate("", xy=(9.4, 3.4), xytext=(6.0, 3.4), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.text(8.8, 3.65, "$x_o$", fontsize=11, fontweight="bold")
    ax.plot(7.6, 3.4, "o", color="#111827")
    ax.add_patch(patches.FancyBboxPatch((3.8, 0.7), 2.2, 1.2, boxstyle="round,pad=0.1", facecolor="#E8F5E9", edgecolor="#2E7D32", lw=1.8))
    ax.text(4.9, 1.3, "Feedback\nNetwork $\\beta$", ha="center", va="center", fontweight="bold")
    ax.plot([7.6, 7.6], [3.4, 1.3], color="#111827", lw=1.6)
    ax.annotate("", xy=(6.0, 1.3), xytext=(7.6, 1.3), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.plot([3.8, 2.0], [1.3, 1.3], color="#111827", lw=1.6)
    ax.annotate("", xy=(2.0, 3.05), xytext=(2.0, 1.3), arrowprops=dict(arrowstyle="->", lw=1.8))
    ax.text(2.35, 2.1, "$x_f = \\beta x_o$", fontweight="bold", color="#2E7D32")
    ax.set_title("Ideal Unilateral Negative-Feedback Block Diagram", fontweight="bold")
    fig.savefig("assets/Figure-17.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_17_2():
    """Figure 17.2: Gain-bandwidth trade-off of negative feedback."""
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    fig.patch.set_facecolor("white")
    f = np.logspace(1, 6, 400)
    a_ol = 60 - 10 * np.log10(1 + (f / 1e3)**2)
    a_cl = 20 - 10 * np.log10(1 + (f / 1e5)**2)
    ax.plot(f, a_ol, color="#1565C0", lw=2.4, label="Open-Loop $A_0$ ($f_H$)")
    ax.plot(f, a_cl, color="#C62828", lw=2.4, label="Closed-Loop $A_{f0}$ ($f_{Hf}$)")
    ax.set_xscale("log"); ax.set_ylim(0, 65)
    ax.set_xlabel("Frequency $f$ (Hz)"); ax.set_ylabel("Gain Magnitude (dB)")
    ax.set_title("Gain–Bandwidth Trade-Off with Negative Feedback", fontweight="bold")
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.grid(True, ls="--", alpha=0.4)
    ax.legend(loc="upper right", fontsize=9)
    fig.savefig("assets/Figure-17.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_17_3():
    """Figure 17.3: Four canonical negative-feedback topologies."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.4))
    fig.patch.set_facecolor("white")
    titles = ["(a) Voltage-Series (Series–Shunt)", "(b) Voltage-Shunt (Shunt–Shunt)",
              "(c) Current-Series (Series–Series)", "(d) Current-Shunt (Shunt–Series)"]
    gains = ["$A_v = V_o/V_s$", "$R_m = V_o/I_s$", "$G_m = I_o/V_s$", "$A_i = I_o/I_s$"]
    for ax, t, g in zip(axes.flat, titles, gains):
        ax.set_xlim(0, 8); ax.set_ylim(0, 4.5); ax.axis("off")
        ax.add_patch(patches.FancyBboxPatch((2.2, 2.5), 3.6, 1.3, boxstyle="round,pad=0.08", facecolor="#E3F2FD", edgecolor="#1565C0", lw=1.6))
        ax.text(4.0, 3.15, f"Amplifier\n{g}", ha="center", va="center", fontweight="bold")
        ax.add_patch(patches.FancyBboxPatch((2.6, 0.5), 2.8, 1.1, boxstyle="round,pad=0.08", facecolor="#E8F5E9", edgecolor="#2E7D32", lw=1.6))
        ax.text(4.0, 1.05, "Feedback $\\beta$", ha="center", va="center", fontweight="bold")
        ax.plot([0.4, 2.2], [3.3, 3.3], color="#111827", lw=1.6)
        ax.plot([5.8, 7.6], [3.3, 3.3], color="#111827", lw=1.6)
        ax.plot([1.3, 1.3, 2.6], [3.0, 1.05, 1.05], color="#111827", lw=1.6)
        ax.plot([6.7, 6.7, 5.4], [3.3, 1.05, 1.05], color="#111827", lw=1.6)
        ax.set_title(t, fontweight="bold")
    fig.tight_layout()
    fig.savefig("assets/Figure-17.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_17_4():
    """Figure 17.4: Practical discrete realizations of the four feedback topologies."""
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 6.8))
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=9.5)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Vdd().at(q.collector).label("$+V_{CC}$")
        d += elm.Dot(open=True).at(q.base).label("$v_s$", loc="left")
        d += elm.Dot().at(q.emitter)
        d.push(); d += elm.Resistor().down().label("$R_E$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Line().right().length(1.0); d += elm.Dot(open=True).label("$v_o$", loc="right")
        d.draw(show=False, canvas=axes[0, 0])
        axes[0, 0].set_aspect("equal")
    axes[0, 0].set_title("(a) Voltage-Series (Emitter Follower)", fontweight="bold"); axes[0, 0].axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=9.5)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Dot().at(q.collector)
        d.push(); d += elm.Resistor().up().label("$R_C$", loc="bot"); d += elm.Vdd().label("$+V_{CC}$"); d.pop()
        d.push(); d += elm.Line().right().length(1.0); d += elm.Dot(open=True).label("$v_o$", loc="right"); d.pop()
        d += elm.Line().left().length(1.8); d += elm.Resistor().down().toy(q.base).label("$R_f$")
        d += elm.Dot(); d.push(); d += elm.Line().right().tox(q.base); d.pop()
        d += elm.Dot(open=True).label("$i_s$", loc="left")
        d += elm.Ground().at(q.emitter)
        d.draw(show=False, canvas=axes[0, 1])
        axes[0, 1].set_aspect("equal")
    axes[0, 1].set_title("(b) Voltage-Shunt ($R_f$ Collector–Base)", fontweight="bold"); axes[0, 1].axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.2, fontsize=9.5)
        d += (q := elm.BjtNpn(circle=True))
        d += elm.Resistor().up().at(q.collector).label("$R_C$", loc="bot"); d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Dot(open=True).at(q.base).label("$v_s$", loc="left")
        d += elm.Resistor().down().at(q.emitter).label("$R_E$", loc="bot"); d += elm.Ground()
        d += elm.Dot(open=True).at(q.collector).label("$i_o$", loc="right")
        d.draw(show=False, canvas=axes[1, 0])
        axes[1, 0].set_aspect("equal")
    axes[1, 0].set_title("(c) Current-Series (Unbypassed $R_E$)", fontweight="bold"); axes[1, 0].axis("off")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.0, fontsize=9.5)
        d += (q1 := elm.BjtNpn(circle=True).label("$Q_1$"))
        d += elm.Resistor().up().at(q1.collector).label("$R_{C1}$"); d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Ground().at(q1.emitter)
        d += elm.Line().right().at(q1.collector).length(1.2)
        d += (q2 := elm.BjtNpn(circle=True).anchor("base").label("$Q_2$", loc="right"))
        d += elm.Resistor().up().at(q2.collector).label("$R_{C2}$", loc="bot"); d += elm.Vdd().label("$+V_{CC}$")
        d += elm.Dot().at(q2.emitter)
        d.push(); d += elm.Resistor().down().label("$R_{E2}$", loc="bot"); d += elm.Ground(); d.pop()
        d += elm.Resistor().left().tox(q1.base).label("$R_f$", loc="bot")
        d += elm.Line().up().toy(q1.base)
        d.draw(show=False, canvas=axes[1, 1])
        axes[1, 1].set_aspect("equal")
    axes[1, 1].set_title("(d) Current-Shunt (2-Stage $R_f$ Feedback)", fontweight="bold"); axes[1, 1].axis("off")

    fig.tight_layout()
    fig.savefig("assets/Figure-17.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_17_5():
    """Figure 17.5: Nyquist polar plot and Bode magnitude/phase stability margins."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6))
    fig.patch.set_facecolor("white")
    w = np.logspace(-1, 2, 400)
    T = 1.4 / ((1 + 1j * w)**3)
    ax1.plot(T.real, T.imag, color="#1565C0", lw=2.3, label="$T(j\\omega)$")
    th = np.linspace(0, 2 * np.pi, 200)
    ax1.plot(np.cos(th), np.sin(th), ":", color="#64748B", lw=1.2, label="Unit Circle $|T|=1$")
    ax1.plot(-1, 0, "o", color="#C62828", ms=6); ax1.text(-1.05, 0.12, "$(-1, j0)$", color="#C62828", fontweight="bold", ha="right")
    ax1.spines["left"].set_position("zero"); ax1.spines["bottom"].set_position("zero")
    ax1.spines["right"].set_visible(False); ax1.spines["top"].set_visible(False)
    ax1.set_title("(a) Nyquist Polar Plot", fontweight="bold"); ax1.legend(fontsize=8.5)

    T2 = 5.0 / ((1 + 1j * w) * (1 + 1j * w / 3.0) * (1 + 1j * w / 10.0))
    ax2.plot(w, 20 * np.log10(np.abs(T2)), color="#1565C0", lw=2.2, label="$|T(j\\omega)|_{\\mathrm{dB}}$")
    ax2.plot(w, np.unwrap(np.angle(T2)) * 180 / np.pi, color="#6A1B9A", lw=2.2, label="$\\angle T(j\\omega)$")
    ax2.axhline(0, color="#111827", ls="--", lw=1.0); ax2.axhline(-180, color="#C62828", ls="--", lw=1.0)
    ax2.set_xscale("log"); ax2.set_ylim(-220, 40)
    ax2.set_title("(b) Gain Margin (GM) & Phase Margin (PM)", fontweight="bold"); ax2.legend(fontsize=8.5)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, ls="--", alpha=0.4)
    fig.tight_layout()
    fig.savefig("assets/Figure-17.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_17_1()
    draw_fig_17_2()
    draw_fig_17_3()
    draw_fig_17_4()
    draw_fig_17_5()
    print("Chapter 17 figures generated.")
