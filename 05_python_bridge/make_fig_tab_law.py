"""Figura da lei coesiva tabelada (0 K): fig08_tabulated_law.pdf.

(a) lei MS (Hmob11) contra as leis Xu-Needleman e bilinear calibradas;
(b) caminhos Riks da barra com a lei tabelada em torno de L_snap = M0/Ks,max = 1.12 nm;
(c) barras a 0 K: LAMMPS MS contra Abaqus com a lei tabelada e com Xu-Needleman.
Le apenas ficheiros do repositorio (czm_tab_0K.json, czm_0K_params.json, *_curve.csv, bar0K_L*nm_full.dat).
"""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BAR, BR, ABQ, FIG = ROOT/"04_lammps_bars", ROOT/"05_python_bridge", ROOT/"06_abaqus_bars", ROOT/"08_report/figs"
tab = json.loads((ABQ/"czm_tab_0K.json").read_text())
czm0 = json.loads((BR/"czm_0K_params.json").read_text())

def load_abq(jn):
    d = np.loadtxt(ABQ/f"{jn}_curve.csv", delimiter=",", skiprows=1)
    return d[:, 3], d[:, 6]

plt.rcParams.update({"font.size": 11, "axes.titlesize": 11.0, "axes.labelsize": 11, "legend.fontsize": 8.2, "axes.grid": True, "grid.alpha": 0.28})
fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(15.5, 4.4))

# (a) leis
dd, tt = np.array(tab["curve_delta_nm"]), np.array(tab["curve_T_GPa"])
t0, Gc = tab["t0_md_GPa"], tab["Gc_md_Jm2"]
dc = 0.1 * czm0["xu_needleman_0K_exact"]["dc_A"]          # nm
d0, df = 0.1 * czm0["bilinear_0K"]["d0_A"], 0.1 * czm0["bilinear_0K"]["df_A"]
x = np.linspace(0, 0.32, 600)
a1.plot(dd, tt, "-", color="k", lw=2.2, label="MS Hmob11 (tabulated in Abaqus)")
a1.plot(x, t0 * (x/dc) * np.exp(1 - x/dc), "--", color="C0", lw=1.7, label="Xu--Needleman")
a1.plot(x, np.where(x < d0, t0*x/d0, np.clip(t0*(df - x)/(df - d0), 0, None)), ":", color="C1", lw=1.9, label="Bilinear (sharp)")
a1.set(xlim=(0, 0.32), ylim=(0, 17), xlabel=r"Opening $\delta$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
       title="(a) 0 K laws: same $t_0$ and $G_c$, different softening")
a1.legend(loc="upper right")

# (b) Riks em torno de L_snap da lei tabelada
for jn, col, lbl in [("bar0K_L1nm_tab", "C0", r"$L=1.0$ nm (stable)"),
                     ("bar0K_L1p1nm_tab", "C2", r"$L=1.1$ nm (threshold)"),
                     ("bar0K_L1p2nm_tab", "C3", r"$L=1.2$ nm (snap-back)"),
                     ("bar0K_L2nm_tab", "k", r"$L=2.0$ nm")]:
    u, t = load_abq(jn); a2.plot(u, t, "-", color=col, lw=1.8, label=lbl)
a2.set(xlim=(0, 0.36), ylim=(0, 17), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
       title=r"(b) Tabulated law: $M_0/K_{s,\max} = %.2f$ nm" % tab["L_snap_tab_PBC_nm"])
a2.legend(loc="lower left")

# (c) barras 0 K
cols = {2: "C4", 5: "C0", 10: "C2", 20: "C1"}
FE = {2: "bar0K_L2nm_tab", 5: "bar0K_L5nm_tab", 10: "bar0K_L10nm_tab_r2", 20: "bar0K_L20nm_tab"}
for L in [2, 5, 10, 20]:
    md = np.loadtxt(BAR/f"bar0K_L{L}nm_full.dat", comments="#")
    a3.plot(md[:, 0]*0.1, md[:, 1], "-", color=cols[L], lw=2.0, label=rf"MS $L={L}$ nm")
    u, t = load_abq(FE[L]); a3.plot(u, t, "--", color=cols[L], lw=1.6, label="FE tabulated" if L == 2 else None)
    u, t = load_abq(f"bar0K_L{L}nm_xn"); a3.plot(u, t, ":", color=cols[L], lw=1.5, label="FE XN" if L == 2 else None)
a3.set(xlim=(0, 2.6), ylim=(-0.5, 17.5), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
       title="(c) 0 K bars: MS vs. Abaqus (tabulated, XN)")
a3.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.16), fontsize=7.5, frameon=False)
fig.tight_layout(); fig.savefig(FIG/"fig08_tabulated_law.pdf", bbox_inches="tight"); plt.close(fig)
print("OK: fig08_tabulated_law.pdf")
