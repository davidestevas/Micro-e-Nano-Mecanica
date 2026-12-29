import json, re
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CZM, BAR, BR, ABQ, FIG = ROOT/"03_lammps_czm_pull", ROOT/"04_lammps_bars", ROOT/"05_python_bridge", ROOT/"06_abaqus_bars", ROOT/"08_report/figs"

elast = json.loads((BR/"cu_elastic_summary.json").read_text())
czm0 = json.loads((BR/"czm_0K_params.json").read_text())
czm300 = json.loads((BR/"czm_300K_params.json").read_text())
stats = json.loads((BR/"all_computed_stats.json").read_text())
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

plt.rcParams.update({"font.size": 11, "axes.titlesize": 11.2, "axes.labelsize": 11, "legend.fontsize": 8.4, "axes.grid": True, "grid.alpha": 0.28})

# --- FIG 2: CZM Laws (0 K tight bracket + 300 K 3-seed band from JSON) ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4))
for tag, col, lbl in [("Hmob08","C0",r"$L_{\mathrm{mob}}=0.77$ nm (stable)"),
                      ("Hmob11","k", r"$L_{\mathrm{mob}}=1.06$ nm (Ref.)"),
                      ("Hmob11p6","C4",r"$L_{\mathrm{mob}}=1.23$ nm (snap-back)"),
                      ("Hmob15","C3",r"$L_{\mathrm{mob}}=1.57$ nm (snap-back)"),
                      ("Hmob25","C1",r"$L_{\mathrm{mob}}=2.55$ nm (snap-back)")]:
    p = CZM/f"pull0K_{tag}.dat"
    Lm = float(re.search(r"Lmob0=([0-9.\-]+)", p.read_text().splitlines()[0]).group(1))
    a = np.loadtxt(p, comments="#")
    ax1.plot((a[:,1]-a[:,2]*Lm/M0)*0.1, a[:,2], color=col, lw=2.2 if tag=="Hmob11" else 1.4, label=lbl)
dd = np.linspace(0, 0.55, 400)
b0, x0 = czm0["bilinear_0K"], czm0["xu_needleman_0K_exact"]
ax1.plot([0, b0["d0_A"]*0.1, b0["df_A"]*0.1], [0, b0["t0_GPa"], 0], "k--", lw=1.7, label="Bilinear (0 K)")
ax1.plot(dd, xn(dd, x0["t0_GPa"], x0["dc_A"]*0.1), "C2:", lw=2.3, label="Xu-Needleman (0 K)")
ax1.set(xlim=(-0.01, 0.48), ylim=(-0.5, 17.5), xlabel=r"Cohesive separation $\delta$ (nm)",
        ylabel=r"Normal traction $T_n$ (GPa)", title=r"(a) 0 K extraction ($1.06<L_{\mathrm{snap}}<1.23$ nm)")
ax1.legend(loc="upper right")

p0 = CZM/"pull0K_Hmob11.dat"
Lm0 = float(re.search(r"Lmob0=([0-9.\-]+)", p0.read_text().splitlines()[0]).group(1))
a0 = np.loadtxt(p0, comments="#")
ax2.plot((a0[:,1]-a0[:,2]*Lm0/M0)*0.1, a0[:,2], "k-", lw=2.1, label=rf"0 K MS ($G_c={b0['Gc_Jm2']:.2f}$ J/m$^2$)")
dg = np.linspace(0, 0.65, 400)
s3 = []
for vt in ["v10ms", "v10ms_s2", "v10ms_s3"]:
    Lm = float(re.search(r"Lmob0=([0-9.\-]+)", (CZM/f"pull300K_{vt}_meta.txt").read_text()).group(1))
    a = np.loadtxt(CZM/f"pull300K_{vt}.dat", comments="#")
    ts = mavg(a[:,2], 15)
    s3.append(np.interp(dg, (a[:,1]-ts*Lm/M300)*0.1, ts))
s3 = np.array(s3)
c3 = stats["czm_300K_10ms_3seeds"]
ax2.fill_between(dg, s3.mean(0)-s3.std(0,ddof=1), s3.mean(0)+s3.std(0,ddof=1), color="C0", alpha=0.22)
ax2.plot(dg, s3.mean(0), "C0-", lw=2.0, label=rf"300 K 10 m/s ($N=3$: ${c3['Gc_mean']:.2f}\pm{c3['Gc_sd']:.2f}$ J/m$^2$)")
Lm1 = float(re.search(r"Lmob0=([0-9.\-]+)", (CZM/"pull300K_v1ms_meta.txt").read_text()).group(1))
a1 = np.loadtxt(CZM/"pull300K_v1ms.dat", comments="#"); ts1 = mavg(a1[:,2], 15)
r1 = czm300["v1ms"]
ax2.plot((a1[:,1]-ts1*Lm1/M300)*0.1, ts1, "C1-", lw=1.8, label=rf"300 K 1 m/s ($G_c={r1['Gc_Jm2']:.2f}$ J/m$^2$)")
ax2.plot([0, r1["d0_bil_A"]*0.1, r1["df_bil_A"]*0.1], [0, r1["t0_smooth_GPa"], 0], "C1--", lw=1.5, label="Bilinear (300 K, 1 m/s)")
ax2.plot(dg, xn(dg, r1["t0_smooth_GPa"], r1["dc_xn_exact_A"]*0.1), "C3:", lw=2.2, label="Xu-Needleman (300 K, 1 m/s)")
ax2.set(xlim=(-0.01, 0.65), ylim=(-0.5, 17.5), xlabel=r"Cohesive separation $\delta$ (nm)",
        ylabel=r"Normal traction $T_n$ (GPa)", title="(b) 300 K rate dependence and 3-seed scatter")
ax2.legend(loc="upper right")
fig.tight_layout(); fig.savefig(FIG/"fig02_czm_laws.pdf", bbox_inches="tight"); plt.close(fig)

# --- FIG 3: Abaqus Riks snap-back with tight brackets at BOTH 0 K and 300 K ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4))
for jn, col, ls, lbl in [("bar0K_L1p5nm_xn","C0","-",r"$L=1.5$ nm XN (stable)"),
                         ("bar0K_L1p6nm_xn","C2","-",r"$L=1.6$ nm XN (snap-back)"),
                         ("bar0K_L2p6nm_bilin","C1","--",r"$L=2.6$ nm Bilin (stable)"),
                         ("bar0K_L2p7nm_bilin","C3","--",r"$L=2.7$ nm Bilin (snap-back)"),
                         ("bar0K_L5nm_xn","k","-",r"$L=5.0$ nm XN"),
                         ("bar0K_L5nm_bilin","k","--",r"$L=5.0$ nm Bilin")]:
    u, t = load_abq(jn); ax1.plot(u, t, ls, color=col, lw=1.9, label=lbl)
ax1.set(xlim=(0, 0.53), ylim=(0, 17.0), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(a) 0 K brackets: XN 1.5–1.6 nm, Bilin 2.6–2.7 nm")
ax1.legend(loc="center right")

for jn, col, ls, lbl in [("bar300Kmean_L2p1nm_xn","C0","-",r"$L=2.1$ nm XN (stable)"),
                         ("bar300Kmean_L2p2nm_xn","C2","-",r"$L=2.2$ nm XN (snap-back)"),
                         ("bar300Kmean_L3p7nm_bilin","C1","--",r"$L=3.7$ nm Bilin (stable)"),
                         ("bar300Kmean_L3p8nm_bilin","C3","--",r"$L=3.8$ nm Bilin (snap-back)"),
                         ("bar300Kmean_L5nm_xn","k","-",r"$L=5.0$ nm XN"),
                         ("bar300Kmean_L5nm_bilin","k","--",r"$L=5.0$ nm Bilin")]:
    u, t = load_abq(jn); ax2.plot(u, t, ls, color=col, lw=1.9, label=lbl)
ax2.set(xlim=(0, 0.72), ylim=(0, 17.0), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title=r"(b) 300 K (3-seed mean law): XN 2.1–2.2 nm, Bilin 3.7–3.8 nm")
ax2.legend(loc="center right")
fig.tight_layout(); fig.savefig(FIG/"fig03_abaqus_snapback.pdf", bbox_inches="tight"); plt.close(fig)

# --- FIG 4: LAMMPS vs Abaqus bars ---
ug = np.linspace(0.0, 1.20, 600)
stags = ["L5nm_v10ms", "L5nm_v10ms_s2", "L5nm_v10ms_s3", "L5nm_v10ms_s4", "L5nm_v10ms_s5"]
sc = np.array([np.interp(ug, np.loadtxt(BAR/f"bar300K_{t}.dat", comments="#")[:,1]*0.1,
                         mavg(np.loadtxt(BAR/f"bar300K_{t}.dat", comments="#")[:,2], 15)) for t in stags])
sm, ss = sc.mean(0), sc.std(0, ddof=1)
# FE a 300 K: lei da media de 3 sementes (dt 0.5 fs); L = 20 nm e o job repetido _r2
FE300 = {10: "bar300Kmean_L10nm_xn", 20: "bar300Kmean_L20nm_xn_r2", 40: "bar300Kmean_L40nm_xn"}
cols = {2: "C4", 5: "C0", 10: "C2", 20: "C1", 40: "C3"}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5))
for L in [2, 5, 10, 20, 40]:
    md = np.loadtxt(BAR/f"bar0K_L{L}nm_full.dat", comments="#")
    ax1.plot(md[:,0]*0.1, md[:,1], "-", color=cols[L], lw=2.0, label=rf"MD $L={L}$ nm")
    ua, ta = load_abq(f"bar0K_L{L}nm_xn")
    ax1.plot(ua, ta, "--", color=cols[L], lw=1.6, label=rf"FE XN $L={L}$ nm" if L in (5,20,40) else None)
    if L in (5, 10, 20):
        ub, tb = load_abq(f"bar0K_L{L}nm_bilin")
        ax1.plot(ub, tb, ":", color=cols[L], lw=1.7, label=r"FE Bilin ($5,10,20$ nm)" if L==5 else None)
ax1.set(xlim=(0, 5.2), ylim=(-0.5, 17.5), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title="(a) 0 K bars: LAMMPS MS vs. Abaqus XN & Bilinear")
ax1.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.16), fontsize=7.5, frameon=False)

ax2.fill_between(ug, sm-ss, sm+ss, color="C0", alpha=0.22)
ax2.plot(ug, sm, "-", color="C0", lw=2.0, label=r"MD $L=5$ nm (5-seed mean$\pm$SD)")
ua5, ta5 = load_abq("bar300Kmean_L5nm_xn"); ax2.plot(ua5, ta5, "--", color="C0", lw=1.6, label="FE XN $L=5$ nm")
for L in [10, 20, 40]:
    md = np.loadtxt(BAR/f"bar300K_L{L}nm_v10ms_full.dat", comments="#")
    ax2.plot(md[:,0]*0.1, mavg(md[:,1], 15), "-", color=cols[L], lw=1.9, label=rf"MD $L={L}$ nm")
    ua, ta = load_abq(FE300[L]); ax2.plot(ua, ta, "--", color=cols[L], lw=1.6, label=rf"FE XN $L={L}$ nm")
ax2.set(xlim=(0, 6.0), ylim=(-2.5, 17.5), xlabel="Total displacement $u$ (nm)", ylabel=r"Normal traction $T_n$ (GPa)",
        title="(b) 300 K (10 m/s) bars: LAMMPS MD vs. Abaqus XN")
# legenda fora dos eixos: em (b) tapava as curvas de L = 5-10 nm
ax2.legend(ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.16), fontsize=7.5, frameon=False)
fig.tight_layout(); fig.savefig(FIG/"fig04_lammps_vs_abaqus_bars.pdf", bbox_inches="tight"); plt.close(fig)
print("OK: fig02, fig03, fig04 atualizadas sem numeros hardcoded.")
