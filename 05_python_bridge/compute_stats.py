import json, re, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "06_abaqus_bars"))
import make_bar_inp as mb

trapz = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

def mavg(y, w=15):
    p = w // 2
    return np.convolve(np.pad(y, (p, p), mode="edge"), np.ones(w)/w, mode="valid")[:len(y)]

elast = json.loads((ROOT / "05_python_bridge/cu_elastic_summary.json").read_text())
czm0 = json.loads((ROOT / "05_python_bridge/czm_0K_params.json").read_text())
czm300 = json.loads((ROOT / "05_python_bridge/czm_300K_params.json").read_text())
M0 = elast["T_0K"]["M_free_shear_310_GPa"]
M300 = elast["T_300K"]["M_free_shear_310_GPa"]

# 1. Pure [310] bulk anharmonicity (0 K and 300 K)
b0 = np.loadtxt(ROOT / "01_lammps_bulk/bulk310_anharmonic_0K.dat", comments="#")
b3 = np.loadtxt(ROOT / "01_lammps_bulk/bulk310_anharmonic_300K.dat", comments="#")
bar0_5 = np.loadtxt(ROOT / "04_lammps_bars/bar0K_L5nm_full.dat", comments="#")
t_bar0 = float(bar0_5[:, 1].max())
eps_at_tbar0 = float(np.interp(t_bar0, b0[:, 1], b0[:, 0]))
Msec_0K_at_tbar = float(t_bar0 / eps_at_tbar0)
Msec_300K_12 = float(np.interp(0.12, b3[:, 0], b3[:, 2]))
Msec_300K_13 = float(np.interp(0.13, b3[:, 0], b3[:, 2]))

# 2. 3-seed CZM 300 K (10 m/s)
t0s, gcs = [], []
for tag in ["v10ms", "v10ms_s2", "v10ms_s3"]:
    Lm = float(re.search(r"Lmob0=([0-9.\-]+)", (ROOT / f"03_lammps_czm_pull/pull300K_{tag}_meta.txt").read_text()).group(1))
    a = np.loadtxt(ROOT / f"03_lammps_czm_pull/pull300K_{tag}.dat", comments="#")
    ts = mavg(a[:, 2], 15)
    d = (a[:, 1] - ts * Lm / M300) * 0.1
    t0s.append(float(ts.max()))
    gcs.append(float(trapz(ts, d)))
t0s, gcs = np.array(t0s), np.array(gcs)

# 3. 5-seed L=5 nm 300 K + paired 3-seed dt = 1.0, 0.5, 0.25 fs + pooled dt <= 0.5 fs
def bar300_peak(fname, col_u=1, col_t=2, w=15):
    a = np.loadtxt(ROOT / f"04_lammps_bars/{fname}", comments="#")
    s = mavg(a[:, col_t], w); ip = int(np.argmax(s))
    return float(s[ip]), float(a[ip, col_u] * 0.1)

s5_t, s5_u = zip(*[bar300_peak(f"bar300K_{t}.dat") for t in ["L5nm_v10ms","L5nm_v10ms_s2","L5nm_v10ms_s3","L5nm_v10ms_s4","L5nm_v10ms_s5"]])
s5_t, s5_u = np.array(s5_t), np.array(s5_u)

dt_stats = {}
for lbl, tags in [("dt1p0", ["L5nm_v10ms", "L5nm_v10ms_s2", "L5nm_v10ms_s3"]),
                  ("dt0p5", ["L5nm_v10ms_dt0p5", "L5nm_v10ms_dt0p5_s2", "L5nm_v10ms_dt0p5_s3"]),
                  ("dt0p25", ["L5nm_v10ms_dt0p25", "L5nm_v10ms_dt0p25_s2", "L5nm_v10ms_dt0p25_s3"])]:
    if all((ROOT / f"04_lammps_bars/bar300K_{t}.dat").exists() for t in tags):
        ts_l, us_l = zip(*[bar300_peak(f"bar300K_{t}.dat") for t in tags])
        ts_a, us_a = np.array(ts_l), np.array(us_l)
        dt_stats[lbl] = {"t_mean": round(float(ts_a.mean()), 3), "t_sd": round(float(ts_a.std(ddof=1)), 3),
                         "u_mean": round(float(us_a.mean()), 4), "u_sd": round(float(us_a.std(ddof=1)), 4),
                         "t_vals": [round(x, 3) for x in ts_l], "u_vals": [round(x, 4) for x in us_l]}

u_pool = np.array(dt_stats["dt0p5"]["u_vals"] + dt_stats["dt0p25"]["u_vals"])
t_pool = np.array(dt_stats["dt0p5"]["t_vals"] + dt_stats["dt0p25"]["t_vals"])
se_05_025 = float(np.sqrt(dt_stats["dt0p5"]["u_sd"]**2 / 3.0 + dt_stats["dt0p25"]["u_sd"]**2 / 3.0))
se_pool_vs_5s = float(np.sqrt(u_pool.var(ddof=1) / len(u_pool) + s5_u.var(ddof=1) / len(s5_u)))
dt_pooled = {
    "n_total": int(len(u_pool)),
    "n_per_dt": 3,
    "t_mean": round(float(t_pool.mean()), 3),
    "t_sd": round(float(t_pool.std(ddof=1)), 3),
    "u_mean": round(float(u_pool.mean()), 4),
    "u_sd": round(float(u_pool.std(ddof=1)), 4),
    "sigma_0p5_vs_0p25": round(abs(dt_stats["dt0p5"]["u_mean"] - dt_stats["dt0p25"]["u_mean"]) / se_05_025, 2),
    "sigma_pooled_vs_5seed_1fs": round((float(u_pool.mean()) - float(s5_u.mean())) / se_pool_vs_5s, 2),
}

# 4. 300 K bar peak tractions vs 3-seed mean t0
t0_mean = float(t0s.mean())
t_bars300 = {"L5nm": float(s5_t.mean())}
for L in [10, 20, 40]:
    t_bars300[f"L{L}nm"] = bar300_peak(f"bar300K_L{L}nm_v10ms_full.dat", col_u=0, col_t=1)[0]
dev_300K_vs_mean = {k: {"t_md": round(v, 3), "pct_vs_mean": round((t0_mean - v)/v*100.0, 2)} for k, v in t_bars300.items()}

# 5. Area power-law fit at 300 K (1x1, 2x2, 4x4)
t2x2 = bar300_peak("bar300K_L5nm_v10ms_2x2.dat")[0]
t4x4 = bar300_peak("bar300K_L5nm_v10ms_4x4.dat")[0]
areas = np.array([1.6685, 6.674, 26.696])
t_area = np.array([float(s5_t.mean()), t2x2, t4x4])
beta, log_c = np.polyfit(np.log(areas), np.log(t_area), 1)
t_1um2 = float(np.exp(log_c) * (1.0e6 ** beta))

# 6. Analytical L_snap for filleted bilinear law using make_c1_bilinear_table
def filleted_lsnap(t0, Gc, Kn, M, frac):
    t_init, tab_str = mb.make_c1_bilinear_table(t0, Gc, Kn, frac_fillet=frac)
    d_init = t_init / Kn
    ds, ts = [], []
    for ln in tab_str.strip().splitlines():
        D, dp = [float(x) for x in ln.split(",")]
        d = d_init + dp; ds.append(d); ts.append((1.0 - D) * Kn * d)
    ds, ts = np.array(ds), np.array(ts)
    return float(M / np.max(-np.diff(ts) / np.diff(ds)))

b0p, r10 = czm0["bilinear_0K"], czm300["v10ms"]
fillet_lsnap = {
    "0K": {f"{int(f*100)}pct": round(filleted_lsnap(b0p["t0_GPa"], b0p["Gc_Jm2"], b0p["K0_GPa_per_A"]*10.0, M0, f), 3) for f in (0.10, 0.15, 0.20)},
    "300K_10ms": {f"{int(f*100)}pct": round(filleted_lsnap(r10["t0_smooth_GPa"], r10["Gc_Jm2"], r10["K0_GPa_per_A"]*10.0, M300, f), 3) for f in (0.10, 0.15, 0.20)},
}

# 7. Exact decomposition of 0 K u_peak gap (no double counting)
gap_0K = {
    "strength_pct": round((1.0 - b0p["t0_GPa"]/t_bar0)*100.0, 2),
    "bulk_total_pct": round((1.0 - Msec_0K_at_tbar/M0)*100.0, 2),
    "combined_pct": round((1.0 - (b0p["t0_GPa"]/t_bar0)*(Msec_0K_at_tbar/M0))*100.0, 2),
}

out = {
    "bulk_310": {"eps_0K_at_tbar": round(eps_at_tbar0, 5), "Msec_0K_GPa": round(Msec_0K_at_tbar, 2),
                 "Msec_300K_12pct_GPa": round(Msec_300K_12, 2), "Msec_300K_13pct_GPa": round(Msec_300K_13, 2)},
    "czm_300K_10ms_3seeds": {"t0_mean": round(float(t0s.mean()), 3), "t0_sd": round(float(t0s.std(ddof=1)), 3),
                             "Gc_mean": round(float(gcs.mean()), 3), "Gc_sd": round(float(gcs.std(ddof=1)), 3)},
    "dt_paired_3seeds": dt_stats,
    "dt_pooled_le_0p5": dt_pooled,
    "dev_300K_vs_3seed_mean": dev_300K_vs_mean,
    "area_scaling_300K": {"t_vals": [round(float(x), 3) for x in t_area], "exponent": round(float(beta), 4), "t_1um2_GPa": round(t_1um2, 2)},
    "filleted_bilinear_Lsnap_nm": fillet_lsnap,
    "gap_0K_decomp": gap_0K,
}
(ROOT / "05_python_bridge/all_computed_stats.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))