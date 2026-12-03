import os
import numpy as np
import matplotlib.pyplot as plt
import schemdraw
import schemdraw.elements as elm

os.makedirs("assets", exist_ok=True)


def draw_fig_3_1():
    """Figure 3.1: Half-wave rectifier circuit and waveforms (vs, vL, vD)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=10)
        d += (src := elm.SourceSin().up().label("$v_{\\mathrm{in}}$"))
        d += elm.Line().right().length(0.6)
        d += (xf := elm.Transformer(t1=4, t2=4).right())
        d += elm.Line().left().at(xf.p2).tox(src.start)
        d += elm.Diode().right().at(xf.s1).label("$D$")
        d += elm.Resistor().down().toy(xf.s2).label("$R_L$", loc="bot")
        d += elm.Line().left().tox(xf.s2)
        d += elm.Ground()
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Half-Wave Rectifier Circuit", fontweight="bold"); ax1.axis("off")

    th = np.linspace(0, 4 * np.pi, 500)
    vs = np.sin(th)
    ax2.plot(th, vs, ":", color="#64748B", lw=1.5, label="$v_s(\\theta) = V_m\\sin\\theta$")
    ax2.plot(th, np.maximum(0, vs), color="#1565C0", lw=2.3, label="$v_L(\\theta)$")
    ax2.plot(th, np.minimum(0, vs), "--", color="#C62828", lw=1.8, label="$v_D(\\theta)$")
    ax2.set_xticks([0, np.pi, 2*np.pi, 3*np.pi, 4*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$2\\pi$", "$3\\pi$", "$4\\pi$"])
    ax2.set_yticks([-1, 0, 1]); ax2.set_yticklabels(["$-V_m$", "0", "$+V_m$"])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.set_xlabel("$\\theta = \\omega t$"); ax2.set_ylabel("Voltage")
    ax2.set_title("(b) Waveforms ($v_s, v_L, v_D$)", fontweight="bold")
    ax2.legend(loc="upper right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-3.1.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_3_2():
    """Figure 3.2: Full-wave center-tap rectifier circuit and waveforms (PIV = 2Vm)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), gridspec_kw={"width_ratios": [1.05, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.8, fontsize=10)
        d += (src := elm.SourceSin().up().label("$v_{\\mathrm{in}}$"))
        d += elm.Line().right().length(0.6)
        d += (xf := elm.Transformer(t1=4, t2=6, ct=True).right())
        d += elm.Line().left().at(xf.p2).tox(src.start)
        d += elm.Diode().right().at(xf.s1).label("$D_1$")
        d.push()
        d += elm.Line().down().toy(xf.s2)
        d += elm.Diode().left().reverse().label("$D_2$", loc="bot")
        d.pop()
        d += elm.Line().down().toy(xf.ct)
        d += elm.Dot()
        d += elm.Resistor().right().label("$R_L$")
        d += elm.Ground()
        d += elm.Ground().at(xf.ct)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Full-Wave Center-Tap Rectifier", fontweight="bold"); ax1.axis("off")

    th = np.linspace(0, 4 * np.pi, 500)
    vs = np.sin(th)
    ax2.plot(th, vs, ":", color="#64748B", lw=1.4, label="$v_s(\\theta)$")
    ax2.plot(th, np.abs(vs), color="#1565C0", lw=2.3, label="$v_L(\\theta)$")
    ax2.plot(th, np.where(vs >= 0, 0, 2 * vs), "--", color="#C62828", lw=1.8, label="$v_{D1}(\\theta)$")
    ax2.set_xticks([0, np.pi, 2*np.pi, 3*np.pi, 4*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$2\\pi$", "$3\\pi$", "$4\\pi$"])
    ax2.set_yticks([-2, -1, 0, 1]); ax2.set_yticklabels(["$-2V_m$", "$-V_m$", "0", "$+V_m$"])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.set_xlabel("$\\theta = \\omega t$"); ax2.set_ylabel("Voltage")
    ax2.set_title("(b) Waveforms ($\\mathrm{PIV} = 2V_m$)", fontweight="bold")
    ax2.legend(loc="lower right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-3.2.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_3_3():
    """Figure 3.3: Full-wave bridge rectifier circuit and waveforms (PIV = Vm)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), gridspec_kw={"width_ratios": [1.05, 1.3]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.6, fontsize=10)
        d += (br := elm.Rectifier())
        d += elm.SourceSin().down().at((-2.5, 1.0)).label("$v_s(\\theta)$")
        d += elm.Line().right().tox(br.S)
        d += elm.Line().up().toy(br.S)
        d += elm.Line().up().at((-2.5, 1.0)).toy(br.N)
        d += elm.Line().right().tox(br.N)
        d += elm.Line().right().at(br.E).length(1.2)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Line().left().tox(br.W)
        d += elm.Ground()
        d += elm.Line().up().toy(br.W)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) Full-Wave Bridge Rectifier", fontweight="bold"); ax1.axis("off")

    th = np.linspace(0, 4 * np.pi, 500)
    vs = np.sin(th)
    ax2.plot(th, vs, ":", color="#64748B", lw=1.4, label="$v_s(\\theta)$")
    ax2.plot(th, np.abs(vs), color="#1565C0", lw=2.3, label="$v_L(\\theta)$")
    ax2.plot(th, np.where(vs >= 0, -vs, 0), "--", color="#C62828", lw=1.8, label="$v_{D3}(\\theta)$")
    ax2.set_xticks([0, np.pi, 2*np.pi, 3*np.pi, 4*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$2\\pi$", "$3\\pi$", "$4\\pi$"])
    ax2.set_yticks([-1, 0, 1]); ax2.set_yticklabels(["$-V_m$", "0", "$+V_m$"])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.set_xlabel("$\\theta = \\omega t$"); ax2.set_ylabel("Voltage")
    ax2.set_title("(b) Waveforms ($\\mathrm{PIV} = V_m$)", fontweight="bold")
    ax2.legend(loc="lower right", fontsize=8.5)

    fig.tight_layout()
    fig.savefig("assets/Figure-3.3.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_3_4():
    """Figure 3.4: Effect of diode forward threshold drop V_gamma on bridge rectifier output."""
    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    fig.patch.set_facecolor("white")
    th = np.linspace(0, 2 * np.pi, 500)
    vs_abs = np.abs(np.sin(th))
    vg2 = 0.25
    ax.plot(th, vs_abs, ":", color="#64748B", lw=1.6, label="$|v_s(\\theta)|$")
    ax.plot(th, np.maximum(0, vs_abs - vg2), color="#1565C0", lw=2.5, label="$v_L(\\theta) = |v_s| - 2V_\\gamma$")
    ax.axhline(vg2, color="#C62828", ls="--", lw=1.2, label="$2V_\\gamma$ threshold")
    th1 = np.arcsin(vg2)
    ax.text(th1, -0.06, "$\\theta_1$", ha="center", va="top", fontweight="bold")
    ax.text(np.pi - th1, -0.06, "$\\pi - \\theta_1$", ha="center", va="top", fontweight="bold")
    ax.text(np.pi / 2, 1 - vg2 + 0.04, "$V_m - 2V_\\gamma$", ha="center", fontweight="bold", color="#1565C0")
    ax.set_xticks([0, np.pi, 2*np.pi]); ax.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.set_xlabel("$\\theta = \\omega t$"); ax.set_ylabel("Voltage")
    ax.set_title("Bridge Rectifier Output with Non-Ideal Diode Drop ($2V_\\gamma$)", fontweight="bold")
    ax.legend(loc="upper right", fontsize=9)
    fig.savefig("assets/Figure-3.4.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def draw_fig_3_5():
    """Figure 3.5: Half-wave rectifier with RL-L load without and with freewheeling diode."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 4.2), gridspec_kw={"width_ratios": [1.0, 1.2, 1.2]})
    fig.patch.set_facecolor("white")

    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.5, fontsize=10)
        d += elm.SourceSin().up().label("$v_s$")
        d += elm.Diode().right().label("$D_1$")
        d.push()
        d += elm.Dot()
        d += elm.Diode().down().reverse().label("$D_{\\mathrm{FW}}$")
        d += elm.Dot()
        d += elm.Line().left()
        d.pop()
        d += elm.Line().right().length(1.2)
        d += elm.Resistor().down().label("$R_L$", loc="bot")
        d += elm.Inductor().down().label("$L$", loc="bot")
        d += elm.Line().left().length(1.2)
        d.draw(show=False, canvas=ax1)
        ax1.set_aspect("equal")
    ax1.set_title("(a) $R_L\\text{-}L$ Load + $D_{\\mathrm{FW}}$", fontweight="bold"); ax1.axis("off")

    th = np.linspace(0, 2 * np.pi, 400)
    beta = 1.32 * np.pi
    vl_nofw = np.where(th <= beta, np.sin(th), 0.0)
    il_nofw = np.where(th <= beta, 0.75 * np.maximum(0, np.sin(np.pi * th / beta)) ** 1.3, 0.0)
    ax2.plot(th, np.sin(th), ":", color="#64748B", lw=1.3, label="$v_s$")
    ax2.plot(th, vl_nofw, color="#1565C0", lw=2.3, label="$v_L(\\theta)$")
    ax2.plot(th, il_nofw, "--", color="#C62828", lw=2.0, label="$i_L(\\theta)$")
    ax2.set_xticks([0, np.pi, beta, 2*np.pi]); ax2.set_xticklabels(["0", "$\\pi$", "$\\beta$", "$2\\pi$"])
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False); ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.set_title("(b) Without $D_{\\mathrm{FW}}$ ($\\beta > \\pi$)", fontweight="bold"); ax2.legend(loc="upper right", fontsize=8)

    vl_fw = np.maximum(0, np.sin(th))
    il_fw = np.where(th <= np.pi, 0.75 * np.sin(th * 0.8), 0.75 * np.sin(np.pi * 0.8) * np.exp(-(th - np.pi) / 1.2))
    ax3.plot(th, np.sin(th), ":", color="#64748B", lw=1.3, label="$v_s$")
    ax3.plot(th, vl_fw, color="#2E7D32", lw=2.3, label="$v_L(\\theta) \\geq 0$")
    ax3.plot(th, il_fw, "--", color="#C62828", lw=2.0, label="$i_L(\\theta)$")
    ax3.set_xticks([0, np.pi, 2*np.pi]); ax3.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False); ax3.grid(True, linestyle="--", alpha=0.4)
    ax3.set_title("(c) With Freewheeling Diode", fontweight="bold"); ax3.legend(loc="upper right", fontsize=8)

    fig.tight_layout()
    fig.savefig("assets/Figure-3.5.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_fig_3_1()
    draw_fig_3_2()
    draw_fig_3_3()
    draw_fig_3_4()
    draw_fig_3_5()
    print("Chapter 3 figures generated.")
