import json, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BAR_DIR = ROOT / "04_lammps_bars"
BRIDGE_DIR = ROOT / "05_python_bridge"

def mavg(y, w=15):
    if len(y) < w:
        return y.copy()
    p = w // 2
    pad = np.pad(y, (p, p), mode="edge")
    return np.convolve(pad, np.ones(w) / w, mode="valid")[:len(y)]

def parse300(tag):
    meta = (BAR_DIR / f"bar300K_{tag}_meta.txt").read_text()
    Lmob = float(re.search(r"Lmob0=([0-9.\-]+)", meta).group(1))
    Area = float(re.search(r"Area=([0-9.\-]+)", meta).group(1))
    d = np.loadtxt(BAR_DIR / f"bar300K_{tag}.dat", comments="#")
    ts = mavg(d[:, 2], 15)
    ip = int(np.argmax(ts))
    return {
        "tag": tag, "Lmob0_A": Lmob, "Area_A2": Area,
        "t_pk_smooth_GPa": float(ts[ip]),
        "t_pk_raw_GPa": float(np.max(d[:, 2])),
        "u_pk_nm": float(d[ip, 1] * 0.1),
    }

seeds = [
    "L5nm_v10ms", "L5nm_v10ms_s2", "L5nm_v10ms_s3",
    "L5nm_v10ms_s4", "L5nm_v10ms_s5",
]
sres = [parse300(t) for t in seeds]
ta = np.array([r["t_pk_smooth_GPa"] for r in sres])
ua = np.array([r["u_pk_nm"] for r in sres])

print("=== 1) 5 SEEDS (L=5 nm, 300 K, 10 m/s) ===")
for r in sres:
    print(f"  {r['tag']:<14s} | t_pk={r['t_pk_smooth_GPa']:.3f} GPa | u_pk={r['u_pk_nm']:.4f} nm")
print(f"  MEDIA +/- DP: t_pk = {ta.mean():.3f} +/- {ta.std(ddof=1):.3f} GPa (CV={100*ta.std(ddof=1)/ta.mean():.2f}%)")
print(f"                u_pk = {ua.mean():.4f} +/- {ua.std(ddof=1):.4f} nm (CV={100*ua.std(ddof=1)/ua.mean():.2f}%)")

r2 = parse300("L5nm_v10ms_2x2")
b0 = json.loads((BRIDGE_DIR / "bars_0K_summary.json").read_text())["L5nm"]
d0 = np.loadtxt(BAR_DIR / "bar0K_L5nm_2x2.dat", comments="#")
if abs((d0[1, 0] - d0[0, 0]) - 1.0) < 1e-6:
    u0, t0 = d0[:, 1] * 0.1, d0[:, 2]
else:
    u0, t0 = d0[:, 0] * 0.1, d0[:, 1]
i0 = int(np.argmax(t0))

dt300 = 100 * (r2["t_pk_smooth_GPa"] / ta.mean() - 1)
du300 = 100 * (r2["u_pk_nm"] / ua.mean() - 1)
dt0 = 100 * (t0[i0] / b0["t_peak_GPa"] - 1)
du0 = 100 * (u0[i0] / (b0["u_peak_A"] * 0.1) - 1)

print("\n=== 2) SECCAO 2x2 (2.29 x 2.89 nm, 4480 at.) vs 1x1 ===")
print(f"  300K 2x2: t_pk={r2['t_pk_smooth_GPa']:.3f} GPa ({dt300:+.2f}%), u_pk={r2['u_pk_nm']:.4f} nm ({du300:+.2f}%)")
print(f"    0K 1x1: t_pk={b0['t_peak_GPa']:.3f} GPa, u_pk={b0['u_peak_A']*0.1:.4f} nm, dE={b0.get('dE_end_Jm2', float('nan')):.4f} J/m2")
print(f"    0K 2x2: t_pk={t0[i0]:.3f} GPa ({dt0:+.2f}%), u_pk={u0[i0]:.4f} nm ({du0:+.2f}%), dE={d0[-1,-1]:.4f} J/m2")

out = {
    "seeds_300K_L5nm_10ms": {
        "runs": sres, "n": 5,
        "t_pk_mean_GPa": float(ta.mean()), "t_pk_std_GPa": float(ta.std(ddof=1)),
        "u_pk_mean_nm": float(ua.mean()), "u_pk_std_nm": float(ua.std(ddof=1)),
    },
    "box_size_2x2_L5nm": {
        "T300K_10ms": r2,
        "T0K": {"t_pk_GPa": float(t0[i0]), "u_pk_nm": float(u0[i0]), "dE_end_Jm2": float(d0[-1, -1])},
    },
}
(BRIDGE_DIR / "md_verifications_summary.json").write_text(json.dumps(out, indent=2))
print("\nOK: md_verifications_summary.json")
