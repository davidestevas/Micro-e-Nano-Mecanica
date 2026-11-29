import json, re
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CZM, BR, ABQ = ROOT/"03_lammps_czm_pull", ROOT/"05_python_bridge", ROOT/"06_abaqus_bars"
FIG = ROOT/"08_report/figs"
FIG.mkdir(parents=True, exist_ok=True)

elast = json.loads((BR/"cu_elastic_summary.json").read_text())
czm0 = json.loads((BR/"czm_0K_params.json").read_text())
czm300 = json.loads((BR/"czm_300K_params.json").read_text())
M0, M300 = elast["T_0K"]["M_free_shear_310_GPa"], elast["T_300K"]["M_free_shear_310_GPa"]

def mavg(y, w=15):
    p = w // 2
    return np.convolve(np.pad(y, (p, p), mode="edge"), np.ones(w)/w, mode="valid")[:len(y)]

def load_abq(jn):
    d = np.loadtxt(ABQ/f"{jn}_curve.csv", delimiter=",", skiprows=1)
    return d[:, 3], d[:, 6]

def xn(d, t0, dc):
    x = np.maximum(d, 0.0) / dc
    return t0 * x * np.exp(1.0 - x)

plt.rcParams.update({"font.size": 9.5, "axes.grid": True, "grid.alpha": 0.28})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.2))
for tag, col, lbl in [("Hmob05","C4",r"$L_{\mathrm{mob}}=0.45$ nm"),
                      ("Hmob08","C0",r"$L_{\mathrm{mob}}=0.77$ nm (stable)"),
                      ("Hmob11","k", r"$L_{\mathrm{mob}}=1.06$ nm (Ref.)"),
                      ("Hmob15","C3",r"$L_{\mathrm{mob}}=1.57$ nm (snap-back)"),
                      ("Hmob25","C1",r"$L_{\mathrm{mob}}=2.55$ nm (snap-back)")]:
    p = CZM/f"pull0K_{tag}.dat"
    Lm = float(re.search(r"Lmob0=([0-9.\-]+)", p.read_text().splitlines()[0]).group(1))
    a = np.loadtxt(p, comments="#")
    ax1.plot((a[:,1]-a[:,2]*Lm/M0)*0.1, a[:,2], color=col, lw=2.0 if tag=="Hmob11" else 1.3, label=lbl)

dd = np.linspace(0, 0.55, 400)
b0, x0 = czm0["bilinear_0K"], czm0["xu_needleman_0K_exact"]
ax1.plot([0, b0["d0_A"]*0.1, b0["df_A"]*0.1], [0, b0["t0_GPa"], 0], "k--", lw=1.5, label="Bilinear (0 K)")
ax1.plot(dd, xn(dd, x0["t0_GPa"], x0["dc_A"]*0.1), "C2:", lw=2.1, label="Xu-Needleman (0 K)")
ax1.set(xlim=(-0.01, 0.52), ylim=(-0.5, 17.5), xlabel=r"Cohesive separation $\delta$ (nm)",
        ylabel=r"Normal traction $T_n$ (GPa)", title=r"(a) 0 K extraction: snap-back transition ($L_{\mathrm{snap}}=1.12$ nm)")
ax1.legend(loc="upper right", fontsize=7.4)

p0 = CZM/"pull0K_Hmob11.dat"
Lm0 = float(re.search(r"Lmob0=([0-9.\-]+)", p0.read_text().splitlines()[0]).group(1))
a0 = np.loadtxt(p0, comments="#")
ax2.plot((a0[:,1]-a0[:,2]*Lm0/M0)*0.1, a0[:,2], "k-", lw=2.0,
         label=rf"0 K MS ($t_0={b0['t0_GPa']:.2f}$ GPa, $G_c={b0['Gc_Jm2']:.2f}$ J/m$^2$)")
for vt, col, lbl in [("v10ms","C0","300 K (10 m/s)"), ("v1ms","C1","300 K (1 m/s)")]:
    Lm = float(re.search(r"Lmob0=([0-9.\-]+)", (CZM/f"pull300K_{vt}_meta.txt").read_text()).group(1))
    a = np.loadtxt(CZM/f"pull300K_{vt}.dat", comments="#")
    ts = mavg(a[:,2], 15)
    r = czm300[vt]
    ax2.plot((a[:,1]-ts*Lm/M300)*0.1, ts, color=col, lw=1.7,
             label=rf"{lbl} ($t_0={r['t0_smooth_GPa']:.2f}$ GPa, $G_c={r['Gc_Jm2']:.2f}$ J/m$^2$)")
r1, dd2 = czm300["v1ms"], np.linspace(0, 0.70, 400)
ax2.plot([0, r1["d0_bil_A"]*0.1, r1["df_bil_A"]*0.1], [0, r1["t0_smooth_GPa"], 0], "C1--", lw=1.4, label="Bilinear (300 K, 1 m/s)")
ax2.plot(dd2, xn(dd2, r1["t0_smooth_GPa"], r1["dc_xn_exact_A"]*0.1), "C3:", lw=2.0, label="Xu-Needleman (300 K, 1 m/s)")
ax2.set(xlim=(-0.01, 0.65), ylim=(-0.5, 17.5), xlabel=r"Cohesive separation $\delta$ (nm)",
        ylabel=r"Normal traction $T_n$ (GPa)", title="(b) Temperature and loading-rate effects")
ax2.legend(loc="upper right", fontsize=7.4)
fig.tight_layout()
fig.savefig(FIG/"fig01_czm_laws.pdf", bbox_inches="tight")
plt.close(fig)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.2))
cL = {1: "C0", 2: "C2", 3: "C1", 5: "C3"}
for L in [1, 2, 3, 5]:
    u, t = load_abq(f"bar0K_L{L}nm_xn"); ax1.plot(u, t, "-", color=cL[L], lw=1.8, label=rf"$L={L}$ nm (XN)")
    u, t = load_abq(f"bar0K_L{L}nm_bilin"); ax1.plot(u, t, "--", color=cL[L], lw=1.3, alpha=0.85, label=rf"$L={L}$ nm (Bilin)")
ax1.set(xlim=(0, 0.55), ylim=(0, 17.0), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(a) Abaqus Riks at 0 K: $L_{\mathrm{snap}}^{\mathrm{XN}}=1.53$ nm vs. $L_{\mathrm{snap}}^{\mathrm{Bilin}}=2.74$ nm")
ax1.legend(ncol=2, fontsize=7.2)

for L in [2, 3, 5]:
    u, t = load_abq(f"bar300K_L{L}nm_xn"); ax2.plot(u, t, "-", color=cL[L], lw=1.8, label=rf"$L={L}$ nm (XN, 10 m/s)")
    u, t = load_abq(f"bar300K_L{L}nm_bilin"); ax2.plot(u, t, "--", color=cL[L], lw=1.3, alpha=0.85, label=rf"$L={L}$ nm (Bilin, 10 m/s)")
u, t = load_abq("bar300K1ms_L5nm_xn"); ax2.plot(u, t, "k-.", lw=1.6, label=r"$L=5$ nm (XN, 1 m/s)")
ax2.set(xlim=(0, 0.72), ylim=(0, 17.0), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(b) Abaqus Riks at 300 K: $L_{\mathrm{snap}}^{\mathrm{XN}}=2.19$ nm vs. $L_{\mathrm{snap}}^{\mathrm{Bilin}}=3.89$ nm")
ax2.legend(loc="upper right", fontsize=7.4)
fig.tight_layout()
fig.savefig(FIG/"fig02_abaqus_snapback_transition.pdf", bbox_inches="tight")
plt.close(fig)
print("OK: English figs 01 and 02 saved in 08_report/figs/")
