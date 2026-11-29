import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BAR, BR, ABQ, FIG = ROOT/"04_lammps_bars", ROOT/"05_python_bridge", ROOT/"06_abaqus_bars", ROOT/"08_report/figs"

bars0 = json.loads((BR/"bars_0K_summary.json").read_text())
bars300 = json.loads((BR/"bars_300K_summary.json").read_text())
mdv = json.loads((BR/"md_verifications_summary.json").read_text())["seeds_300K_L5nm_10ms"]
gci = json.loads((BR/"gci_r2_summary.json").read_text())

def mavg(y, w=15):
    p = w // 2
    return np.convolve(np.pad(y, (p, p), mode="edge"), np.ones(w)/w, mode="valid")[:len(y)]

def load_abq(jn):
    d = np.loadtxt(ABQ/f"{jn}_curve.csv", delimiter=",", skiprows=1)
    return d[:, 3], d[:, 6]

ug = np.linspace(0.0, 1.20, 600)
stags = ["L5nm_v10ms", "L5nm_v10ms_s2", "L5nm_v10ms_s3", "L5nm_v10ms_s4", "L5nm_v10ms_s5"]
sc = np.array([np.interp(ug, np.loadtxt(BAR/f"bar300K_{t}.dat", comments="#")[:,1]*0.1,
                         mavg(np.loadtxt(BAR/f"bar300K_{t}.dat", comments="#")[:,2], 15)) for t in stags])
sm, ss = sc.mean(axis=0), sc.std(axis=0, ddof=1)
plt.rcParams.update({"font.size": 9.5, "axes.grid": True, "grid.alpha": 0.28})
cols = {2: "C4", 5: "C0", 10: "C2", 20: "C1", 40: "C3"}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.3))
for L in [2, 5, 10, 20, 40]:
    md = np.loadtxt(BAR/f"bar0K_L{L}nm_full.dat", comments="#")
    ax1.plot(md[:,0]*0.1, md[:,1], "-", color=cols[L], lw=1.8, label=rf"LAMMPS $L={L}$ nm")
    ua, ta = load_abq(f"bar0K_L{L}nm_xn")
    ax1.plot(ua, ta, "--", color=cols[L], lw=1.5, alpha=0.9, label=rf"Abaqus XN $L={L}$ nm")
ax1.set(xlim=(0, 5.4), ylim=(-0.5, 17.5), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title="(a) Bicrystal bars at 0 K: LAMMPS MS vs. Abaqus CZM (Riks)")
ax1.legend(ncol=2, fontsize=6.9, loc="lower right")

ax2.fill_between(ug, sm-ss, sm+ss, color="C0", alpha=0.22)
ax2.plot(ug, sm, "-", color="C0", lw=1.8, label=r"LAMMPS $L=5$ nm (mean $\pm$ SD, $N=5$)")
ua5, ta5 = load_abq("bar300K_L5nm_xn"); ax2.plot(ua5, ta5, "--", color="C0", lw=1.5, label=r"Abaqus XN $L=5$ nm")
for L in [10, 20, 40]:
    md = np.loadtxt(BAR/f"bar300K_L{L}nm_v10ms_full.dat", comments="#")
    ax2.plot(md[:,0]*0.1, mavg(md[:,1], 15), "-", color=cols[L], lw=1.7, label=rf"LAMMPS $L={L}$ nm")
    ua, ta = load_abq(f"bar300K_L{L}nm_xn"); ax2.plot(ua, ta, "--", color=cols[L], lw=1.5, label=rf"Abaqus XN $L={L}$ nm")
ax2.set(xlim=(0, 6.2), ylim=(-2.5, 17.5), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title="(b) Bicrystal bars at 300 K (10 m/s): LAMMPS MD vs. Abaqus CZM")
ax2.legend(ncol=2, fontsize=6.8, loc="lower right")
fig.tight_layout(); fig.savefig(FIG/"fig03_lammps_vs_abaqus_bars.pdf", bbox_inches="tight"); plt.close(fig)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.2))
L0 = np.array([2, 5, 10, 20, 40], float)
u0m = [bars0[f"L{int(L)}nm"]["u_peak_A"]*0.1 for L in L0]
u0f = [load_abq(f"bar0K_L{int(L)}nm_xn")[0][np.argmax(load_abq(f"bar0K_L{int(L)}nm_xn")[1])] for L in L0]
L3 = np.array([5, 10, 20, 40], float)
u3m = [mdv["u_pk_mean_nm"]] + [bars300[f"L{int(L)}nm_v10ms"]["u_peak_A"]*0.1 for L in [10, 20, 40]]
u3f = [load_abq(f"bar300K_L{int(L)}nm_xn")[0][np.argmax(load_abq(f"bar300K_L{int(L)}nm_xn")[1])] for L in L3]

ax1.plot(L0, u0m, "ko-", lw=1.8, ms=5.5, label=r"LAMMPS 0 K ($M_{\mathrm{sec}}=136.6$ GPa)")
ax1.plot(L0, u0f, "k--s", lw=1.5, ms=5.0, mfc="w", label=r"Abaqus 0 K ($M_0=177.7$ GPa)")
ax1.errorbar(L3, u3m, yerr=[mdv["u_pk_std_nm"],0,0,0], fmt="C3o-", lw=1.8, ms=5.5, capsize=3, label=r"LAMMPS 300 K ($L=5$: mean$\pm$SD, $N=5$)")
ax1.plot(L3, u3f, "C3--s", lw=1.5, ms=5.0, mfc="w", label=r"Abaqus 300 K ($M_0=171.2$ GPa)")
ax1.set(xlabel="Bar length $L$ (nm)", ylabel=r"Peak displacement $u_{\mathrm{peak}}$ (nm)",
        title=r"(a) Scaling of $u_{\mathrm{peak}}(L)$: bulk anharmonicity effect")
ax1.legend(loc="upper left", fontsize=7.3)

for k in range(5):
    ax2.plot(ug, sc[k], "-", color="C0", lw=0.7, alpha=0.35, label="LAMMPS 10 m/s (5 seeds)" if k==0 else None)
ax2.fill_between(ug, sm-ss, sm+ss, color="C0", alpha=0.18)
ax2.plot(ug, sm, "-", color="C0", lw=2.0, label=rf"Mean 10 m/s ($t_{{\mathrm{{peak}}}}={mdv['t_pk_mean_GPa']:.2f}\pm{mdv['t_pk_std_GPa']:.2f}$ GPa)")
md1 = np.loadtxt(BAR/"bar300K_L5nm_v1ms_full.dat", comments="#")
ax2.plot(md1[:,0]*0.1, mavg(md1[:,1], 15), "-", color="C1", lw=1.8, label="LAMMPS 300 K, 1 m/s")
for jn, col, lbl in [("bar300K_L5nm_xn","C0","Abaqus XN 300 K (10 m/s)"), ("bar300K1ms_L5nm_xn","C1","Abaqus XN 300 K (1 m/s)")]:
    ua, ta = load_abq(jn); ax2.plot(ua, ta, "--", color=col, lw=1.6, label=lbl)
ax2.set(xlim=(0, 1.25), ylim=(-3.0, 17.2), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(b) Rate dependence and thermal scatter ($L=5$ nm, 300 K)")
ax2.legend(loc="lower right", fontsize=7.1)
fig.tight_layout(); fig.savefig(FIG/"fig04_scaling_and_rate.pdf", bbox_inches="tight"); plt.close(fig)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.2))
for jn, lbl, ls in [("gci_pbc_r2_M1","PBC M1 (66 el, 0.500 nm)",":"), ("gci_pbc_r2_M2","PBC M2 (504 el, 0.250 nm)","--"), ("gci_pbc_r2_M3","PBC M3 (3936 el, 0.125 nm)","-")]:
    u, t = load_abq(jn); ax1.plot(u, t, ls, color="C0", lw=1.7, label=lbl)
for jn, lbl, ls in [("gci_free_r2_M1","Free M1 (66 el, 0.500 nm)",":"), ("gci_free_r2_M2","Free M2 (504 el, 0.250 nm)","--"), ("gci_free_r2_M3","Free M3 (3936 el, 0.125 nm)","-")]:
    u, t = load_abq(jn)
    if jn != "gci_free_r2_M3":
        ip = int(np.argmax(t)); ax1.plot(u[:ip+1], t[:ip+1], ls, color="C3", lw=1.7, label=lbl + " (to peak)")
    else:
        ax1.plot(u, t, ls, color="C3", lw=1.7, label=lbl)
ax1.set(xlim=(0, 1.05), ylim=(0, 17.0), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(a) Uniform mesh convergence ($r=2$, $L=5$ nm, 0 K)")
ax1.legend(loc="lower right", fontsize=7.1)

hs, gp, gf = [0.500, 0.250, 0.125], gci["pbc_r2"]["u_pk_nm"], gci["free_r2"]["u_pk_nm"]
ax2.plot(hs, [gp["f3_M1"], gp["f2_M2"], gp["f1_M3"]], "C0o-", lw=1.8, label=rf"PBC ($p={gp['p_obs']:.2f}$, $\mathrm{{GCI}}_{{21}}={gp['GCI21_pct']:.3f}\%$)")
ax2.axhline(gp["f_ext"], color="C0", ls=":", lw=1.0)
ax2.plot(hs, [gf["f3_M1"], gf["f2_M2"], gf["f1_M3"]], "C3s-", lw=1.8, label=rf"Free faces ($p={gf['p_obs']:.2f}$, $\mathrm{{GCI}}_{{21}}={gf['GCI21_pct']:.3f}\%$)")
ax2.axhline(gf["f_ext"], color="C3", ls=":", lw=1.0)
ax2.axvline(0.234, color="k", ls="-.", lw=1.0, alpha=0.6, label=r"$\ell_{cz}/3 = 0.234$ nm ($E_{[310]}$)")
ax2.invert_xaxis()
ax2.set(xlabel="Mesh size $h$ (nm)", ylabel=r"Peak displacement $u_{\mathrm{peak}}$ (nm)",
        title=r"(b) Uniform refinement ($h = 0.50 \to 0.25 \to 0.125$ nm)")
ax2.legend(loc="center right", fontsize=7.4)
fig.tight_layout(); fig.savefig(FIG/"fig05_gci_mesh_convergence.pdf", bbox_inches="tight"); plt.close(fig)
print("OK: English figs 03, 04 and 05 saved in 08_report/figs/")
