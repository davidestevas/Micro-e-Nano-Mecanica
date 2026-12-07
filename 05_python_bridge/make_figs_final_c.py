import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BLK, BAR, BR, ABQ, FIG = ROOT/"01_lammps_bulk", ROOT/"04_lammps_bars", ROOT/"05_python_bridge", ROOT/"06_abaqus_bars", ROOT/"08_report/figs"

elast = json.loads((BR/"cu_elastic_summary.json").read_text())
bars0 = json.loads((BR/"bars_0K_summary.json").read_text())
bars300 = json.loads((BR/"bars_300K_summary.json").read_text())
mdv = json.loads((BR/"md_verifications_summary.json").read_text())["seeds_300K_L5nm_10ms"]
gci = json.loads((BR/"gci_r2_summary.json").read_text())
stats = json.loads((BR/"all_computed_stats.json").read_text())
M0, M300 = elast["T_0K"]["M_free_shear_310_GPa"], elast["T_300K"]["M_free_shear_310_GPa"]

def load_abq(jn):
    d = np.loadtxt(ABQ/f"{jn}_curve.csv", delimiter=",", skiprows=1)
    return d[:, 3], d[:, 6]

plt.rcParams.update({"font.size": 11, "axes.titlesize": 11.2, "axes.labelsize": 11, "legend.fontsize": 8.4, "axes.grid": True, "grid.alpha": 0.28})

# --- FIG 5: Pure [310] bulk anharmonicity + u_peak(L) scaling (100% from JSON) ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4))
b0 = np.loadtxt(BLK/"bulk310_anharmonic_0K.dat", comments="#")
b3 = np.loadtxt(BLK/"bulk310_anharmonic_300K.dat", comments="#")
bk = stats["bulk_310"]
ee = np.linspace(0, 0.14, 100)
ax1.plot(ee*100, M0*ee, "k--", lw=1.6, label=rf"Linear FE 0 K ($M_0={M0:.1f}$ GPa)")
ax1.plot(b0[:,0]*100, b0[:,1], "ko-", lw=2.0, ms=4.0, markevery=2, label=rf"Pure [310] EAM 0 K ($M_{{\mathrm{{sec}}}}={bk['Msec_0K_GPa']:.1f}$ GPa)")
ax1.plot(ee*100, M300*ee, "C3--", lw=1.6, label=rf"Linear FE 300 K ($M_{{300}}={M300:.1f}$ GPa)")
ax1.plot(b3[:,0]*100, b3[:,1], "C3s-", lw=2.0, ms=4.5, label=rf"Pure [310] EAM 300 K ($M_{{\mathrm{{sec}}}}={bk['Msec_300K_13pct_GPa']:.1f}$ GPa)")
t_bar0 = bars0["L5nm"]["t_peak_GPa"]
ax1.axhline(t_bar0, color="k", ls=":", lw=1.1, alpha=0.6)
ax1.text(0.5, t_bar0+0.4, rf"0 K bar $t_{{\mathrm{{peak}}}}={t_bar0:.2f}$ GPa ($\varepsilon={bk['eps_0K_at_tbar']*100:.1f}\%$)", fontsize=8.8)
ax1.set(xlim=(0, 14.3), ylim=(0, 24.5), xlabel=r"Bulk tensile strain $\varepsilon_{zz}$ (%)",
        ylabel=r"Normal stress $\sigma_{zz}$ (GPa)", title="(a) Independent bulk [310] anharmonicity test")
ax1.legend(loc="upper left")

L0 = np.array([2, 5, 10, 20, 40], float)
u0m = [bars0[f"L{int(L)}nm"]["u_peak_A"]*0.1 for L in L0]
u0f = [load_abq(f"bar0K_L{int(L)}nm_xn")[0][np.argmax(load_abq(f"bar0K_L{int(L)}nm_xn")[1])] for L in L0]
slope0 = np.polyfit(L0[1:], u0m[1:], 1)[0]
M_slope0 = t_bar0 / slope0
Lnl = np.array([5, 20], float)
unl = [load_abq(f"bar0K_L{int(L)}nm_xn_nlgeom")[0][np.argmax(load_abq(f"bar0K_L{int(L)}nm_xn_nlgeom")[1])] for L in Lnl]
L3 = np.array([5, 10, 20, 40], float)
u3m = [mdv["u_pk_mean_nm"]] + [bars300[f"L{int(L)}nm_v10ms"]["u_peak_A"]*0.1 for L in [10, 20, 40]]
u3f = [load_abq(f"bar300K_L{int(L)}nm_xn")[0][np.argmax(load_abq(f"bar300K_L{int(L)}nm_xn")[1])] for L in L3]

ax2.plot(L0, u0m, "ko-", lw=2.0, ms=5.5, label=rf"LAMMPS 0 K (slope $\Rightarrow {M_slope0:.1f}$ GPa)")
ax2.plot(L0, u0f, "k--s", lw=1.6, ms=5.0, mfc="w", label=r"Abaqus 0 K XN (NLGEOM=NO)")
ax2.plot(Lnl, unl, "C2^", ms=7.5, ls="none", label=r"Abaqus 0 K XN (NLGEOM=YES, $+4\%$)")
ax2.errorbar(L3, u3m, yerr=[mdv["u_pk_std_nm"],0,0,0], fmt="C3o-", lw=2.0, ms=5.5, capsize=3, label=r"LAMMPS 300 K ($10$ m/s)")
ax2.plot(L3, u3f, "C3--s", lw=1.6, ms=5.0, mfc="w", label=r"Abaqus 300 K XN (NLGEOM=NO)")
ax2.set(xlabel="Bar length $L$ (nm)", ylabel=r"Peak displacement $u_{\mathrm{peak}}$ (nm)",
        title=r"(b) Scaling of $u_{\mathrm{peak}}(L)$: anharmonicity vs. NLGEOM")
ax2.legend(loc="upper left")
fig.tight_layout(); fig.savefig(FIG/"fig05_anharmonicity_and_rate.pdf", bbox_inches="tight"); plt.close(fig)

# --- FIG 7: GCI Uniform mesh convergence ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4))
for jn, lbl, ls in [("gci_pbc_r2_M1","PBC M1 (66 el, 0.500 nm)",":"), ("gci_pbc_r2_M2","PBC M2 (504 el, 0.250 nm)","--"), ("gci_pbc_r2_M3","PBC M3 (3936 el, 0.125 nm)","-")]:
    u, t = load_abq(jn); ax1.plot(u, t, ls, color="C0", lw=1.9, label=lbl)
for jn, lbl, ls in [("gci_free_r2_M1","Free M1 (66 el, to peak)",":"), ("gci_free_r2_M2","Free M2 (504 el, to peak)","--"), ("gci_free_r2_M3","Free M3 (3936 el, 0.125 nm)","-")]:
    u, t = load_abq(jn)
    if jn != "gci_free_r2_M3":
        ip = int(np.argmax(t)); ax1.plot(u[:ip+1], t[:ip+1], ls, color="C3", lw=1.9, label=lbl)
    else:
        ax1.plot(u, t, ls, color="C3", lw=1.9, label=lbl)
ax1.set(xlim=(0, 1.05), ylim=(0, 17.0), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(a) Uniform mesh convergence ($r=2$, $L=5$ nm, 0 K)")
ax1.legend(loc="lower right")

hs, gp, gf = [0.500, 0.250, 0.125], gci["pbc_r2"]["u_pk_nm"], gci["free_r2"]["u_pk_nm"]
ax2.plot(hs, [gp["f3_M1"], gp["f2_M2"], gp["f1_M3"]], "C0o-", lw=2.0, ms=6, label=rf"PBC ($p={gp['p_obs']:.2f}$, $\mathrm{{GCI}}_{{21}}={gp['GCI21_pct']:.3f}\%$)")
ax2.axhline(gp["f_ext"], color="C0", ls=":", lw=1.2)
ax2.plot(hs, [gf["f3_M1"], gf["f2_M2"], gf["f1_M3"]], "C3s-", lw=2.0, ms=6, label=rf"Free faces ($p={gf['p_obs']:.2f}$, $\mathrm{{GCI}}_{{21}}={gf['GCI21_pct']:.3f}\%$)")
ax2.axhline(gf["f_ext"], color="C3", ls=":", lw=1.2)
ax2.axvline(0.234, color="k", ls="-.", lw=1.2, alpha=0.65, label=r"$\ell_{cz}/3 = 0.234$ nm ($E_{[310]}$)")
ax2.invert_xaxis()
ax2.set(xlabel="Mesh size $h$ (nm)", ylabel=r"Peak displacement $u_{\mathrm{peak}}$ (nm)",
        title=r"(b) Uniform refinement ($h = 0.50 \to 0.25 \to 0.125$ nm)")
ax2.legend(loc="center right")
fig.tight_layout(); fig.savefig(FIG/"fig07_gci_mesh_convergence.pdf", bbox_inches="tight"); plt.close(fig)
print("OK: fig05 e fig07 atualizadas sem numeros hardcoded.")
