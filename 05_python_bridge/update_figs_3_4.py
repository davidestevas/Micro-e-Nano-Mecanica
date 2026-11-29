import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BAR, BR, ABQ, FIG = ROOT/"04_lammps_bars", ROOT/"05_python_bridge", ROOT/"06_abaqus_bars", ROOT/"07_report_figs"

bars0 = json.loads((BR/"bars_0K_summary.json").read_text())
bars300 = json.loads((BR/"bars_300K_summary.json").read_text())
mdv = json.loads((BR/"md_verifications_summary.json").read_text())["seeds_300K_L5nm_10ms"]

def mavg(y, w=15):
    if len(y) < w: return y.copy()
    p = w // 2
    return np.convolve(np.pad(y, (p, p), mode="edge"), np.ones(w)/w, mode="valid")[:len(y)]

def load_abq(jn):
    d = np.loadtxt(ABQ/f"{jn}_curve.csv", delimiter=",", skiprows=1)
    return d[:, 3], d[:, 6]

ug = np.linspace(0.0, 1.20, 600)
seed_tags = ["L5nm_v10ms", "L5nm_v10ms_s2", "L5nm_v10ms_s3", "L5nm_v10ms_s4", "L5nm_v10ms_s5"]
seed_curves = []
for t in seed_tags:
    d = np.loadtxt(BAR/f"bar300K_{t}.dat", comments="#")
    seed_curves.append(np.interp(ug, d[:, 1]*0.1, mavg(d[:, 2], 15)))
sc = np.array(seed_curves)
sc_mean, sc_std = sc.mean(axis=0), sc.std(axis=0, ddof=1)

plt.rcParams.update({"font.size": 9.5, "axes.grid": True, "grid.alpha": 0.28})
cols = {2: "C4", 5: "C0", 10: "C2", 20: "C1", 40: "C3"}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4))
for L in [2, 5, 10, 20, 40]:
    md = np.loadtxt(BAR/f"bar0K_L{L}nm_full.dat", comments="#")
    ax1.plot(md[:, 0]*0.1, md[:, 1], "-", color=cols[L], lw=1.8, label=rf"LAMMPS $L={L}$ nm")
    ua, ta = load_abq(f"bar0K_L{L}nm_xn")
    ax1.plot(ua, ta, "--", color=cols[L], lw=1.5, alpha=0.9, label=rf"Abaqus XN $L={L}$ nm")
ax1.set(xlim=(0, 5.4), ylim=(-0.5, 17.5), xlabel="Deslocamento total $u$ (nm)", ylabel=r"Tração normal $T_n$ (GPa)",
        title="(a) Barras bicristal a 0 K: LAMMPS MS vs. Abaqus CZM (Riks)")
ax1.legend(ncol=2, fontsize=7.0, loc="lower right")

ax2.fill_between(ug, sc_mean-sc_std, sc_mean+sc_std, color="C0", alpha=0.22)
ax2.plot(ug, sc_mean, "-", color="C0", lw=1.8, label=r"LAMMPS $L=5$ nm (média $\pm$ DP, $N=5$)")
ua5, ta5 = load_abq("bar300K_L5nm_xn")
ax2.plot(ua5, ta5, "--", color="C0", lw=1.5, alpha=0.9, label=r"Abaqus XN $L=5$ nm")
for L in [10, 20, 40]:
    md = np.loadtxt(BAR/f"bar300K_L{L}nm_v10ms_full.dat", comments="#")
    ax2.plot(md[:, 0]*0.1, mavg(md[:, 1], 15), "-", color=cols[L], lw=1.7, label=rf"LAMMPS $L={L}$ nm")
    ua, ta = load_abq(f"bar300K_L{L}nm_xn")
    ax2.plot(ua, ta, "--", color=cols[L], lw=1.5, alpha=0.9, label=rf"Abaqus XN $L={L}$ nm")
ax2.set(xlim=(0, 6.2), ylim=(-2.5, 17.5), xlabel="Deslocamento total $u$ (nm)", ylabel=r"Tração normal $T_n$ (GPa)",
        title="(b) Barras bicristal a 300 K (10 m/s): LAMMPS MD vs. Abaqus CZM")
ax2.legend(ncol=2, fontsize=6.9, loc="lower right")
fig.tight_layout()
fig.savefig(FIG/"fig03_lammps_vs_abaqus_bars.pdf", bbox_inches="tight")
fig.savefig(FIG/"fig03_lammps_vs_abaqus_bars.png", dpi=220, bbox_inches="tight")
plt.close(fig)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.3))
L0 = np.array([2, 5, 10, 20, 40], float)
u0_md = [bars0[f"L{int(L)}nm"]["u_peak_A"]*0.1 for L in L0]
u0_fe = [load_abq(f"bar0K_L{int(L)}nm_xn")[0][np.argmax(load_abq(f"bar0K_L{int(L)}nm_xn")[1])] for L in L0]
L3 = np.array([5, 10, 20, 40], float)
u3_md = [mdv["u_pk_mean_nm"]] + [bars300[f"L{int(L)}nm_v10ms"]["u_peak_A"]*0.1 for L in [10, 20, 40]]
u3_err = [mdv["u_pk_std_nm"], 0.0, 0.0, 0.0]
u3_fe = [load_abq(f"bar300K_L{int(L)}nm_xn")[0][np.argmax(load_abq(f"bar300K_L{int(L)}nm_xn")[1])] for L in L3]

ax1.plot(L0, u0_md, "ko-", lw=1.8, ms=5.5, label=r"LAMMPS 0 K ($M_{\mathrm{sec}}=136.6$ GPa)")
ax1.plot(L0, u0_fe, "k--s", lw=1.5, ms=5.0, mfc="w", label=r"Abaqus 0 K ($M_0=177.7$ GPa)")
ax1.errorbar(L3, u3_md, yerr=u3_err, fmt="C3o-", lw=1.8, ms=5.5, capsize=3, label=r"LAMMPS 300 K ($L=5$: média$\pm$DP, $N=5$)")
ax1.plot(L3, u3_fe, "C3--s", lw=1.5, ms=5.0, mfc="w", label=r"Abaqus 300 K ($M_0=171.2$ GPa)")
ax1.set(xlabel="Comprimento da barra $L$ (nm)", ylabel=r"Deslocamento no pico $u_{\mathrm{pico}}$ (nm)",
        title=r"(a) Escala de $u_{\mathrm{pico}}(L)$: efeito anarmónico nos grãos")
ax1.legend(loc="upper left", fontsize=7.4)

for k in range(5):
    ax2.plot(ug, sc[k], "-", color="C0", lw=0.7, alpha=0.35, label="LAMMPS 10 m/s (5 sementes)" if k == 0 else None)
ax2.fill_between(ug, sc_mean-sc_std, sc_mean+sc_std, color="C0", alpha=0.18)
ax2.plot(ug, sc_mean, "-", color="C0", lw=2.0, label=rf"Média 10 m/s ($t_{{\mathrm{{pico}}}}={mdv['t_pk_mean_GPa']:.2f}\pm{mdv['t_pk_std_GPa']:.2f}$ GPa)")
md1 = np.loadtxt(BAR/"bar300K_L5nm_v1ms_full.dat", comments="#")
ax2.plot(md1[:, 0]*0.1, mavg(md1[:, 1], 15), "-", color="C1", lw=1.8, label="LAMMPS 300 K, 1 m/s")
for jn, col, lbl in [("bar300K_L5nm_xn","C0","Abaqus XN 300 K (10 m/s)"), ("bar300K1ms_L5nm_xn","C1","Abaqus XN 300 K (1 m/s)")]:
    ua, ta = load_abq(jn)
    ax2.plot(ua, ta, "--", color=col, lw=1.6, label=lbl)
ax2.set(xlim=(0, 1.25), ylim=(-3.0, 17.2), xlabel="Deslocamento total $u$ (nm)", ylabel=r"Tração normal $T_n$ (GPa)",
        title=r"(b) Taxa de deformação e dispersão estocástica ($L=5$ nm, 300 K)")
ax2.legend(loc="lower right", fontsize=7.2)
fig.tight_layout()
fig.savefig(FIG/"fig04_scaling_and_rate.pdf", bbox_inches="tight")
fig.savefig(FIG/"fig04_scaling_and_rate.png", dpi=220, bbox_inches="tight")
plt.close(fig)
print("OK: fig03 e fig04 atualizadas com media +/- DP das 5 sementes.")
