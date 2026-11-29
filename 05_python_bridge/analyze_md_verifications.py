import json, re
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BAR_DIR, BRIDGE_DIR = ROOT / "04_lammps_bars", ROOT / "05_python_bridge"

def mavg(y, w=15):
    if len(y) < w: return y.copy()
    p = w // 2
    return np.convolve(np.pad(y, (p, p), mode="edge"), np.ones(w)/w, mode="valid")[:len(y)]

def parse300(tag):
    meta = (BAR_DIR / f"bar300K_{tag}_meta.txt").read_text()
    Lmob = float(re.search(r"Lmob0=([0-9.\-]+)", meta).group(1))
    Area = float(re.search(r"Area=([0-9.\-]+)", meta).group(1))
    m_nm = re.search(r"Nmob=([0-9]+)", meta)
    nmob = int(m_nm.group(1)) if m_nm else -1
    d = np.loadtxt(BAR_DIR / f"bar300K_{tag}.dat", comments="#")
    ts = mavg(d[:, 2], 15)
    ip = int(np.argmax(ts))
    return {"tag": tag, "Lmob0_A": Lmob, "Area_nm2": Area*0.01, "Nmob": nmob,
            "t_pk_smooth_GPa": float(ts[ip]), "t_pk_raw_GPa": float(np.max(d[:, 2])),
            "u_pk_nm": float(d[ip, 1]*0.1)}

seeds = ["L5nm_v10ms", "L5nm_v10ms_s2", "L5nm_v10ms_s3", "L5nm_v10ms_s4", "L5nm_v10ms_s5"]
sres = [parse300(t) for t in seeds]
ta = np.array([r["t_pk_smooth_GPa"] for r in sres])
ua = np.array([r["u_pk_nm"] for r in sres])

print("=== 1) 5 SEEDS (L=5 nm, 300 K, 10 m/s, seccao 1x1) ===")
for r in sres:
    print(f"  {r['tag']:<14s} | t_pk={r['t_pk_smooth_GPa']:.3f} GPa | u_pk={r['u_pk_nm']:.4f} nm")
print(f"  MEDIA +/- DP: t_pk={ta.mean():.3f} +/- {ta.std(ddof=1):.3f} GPa (CV={100*ta.std(ddof=1)/ta.mean():.2f}%)")
print(f"                u_pk={ua.mean():.4f} +/- {ua.std(ddof=1):.4f} nm (CV={100*ua.std(ddof=1)/ua.mean():.2f}%)")

r2 = parse300("L5nm_v10ms_2x2")
r4 = parse300("L5nm_v10ms_4x4")
b0 = json.loads((BRIDGE_DIR / "bars_0K_summary.json").read_text())["L5nm"]
d0 = np.loadtxt(BAR_DIR / "bar0K_L5nm_2x2.dat", comments="#")
u0, t0 = (d0[:, 1]*0.1, d0[:, 2]) if abs((d0[1,0]-d0[0,0])-1.0) < 1e-6 else (d0[:, 0]*0.1, d0[:, 1])
i0 = int(np.argmax(t0))

print("\n=== 2) TESTE DE SECCAO TRANSVERSAL (L=5 nm) ===")
print(f"  300K 1x1 (N=5, A={sres[0]['Area_nm2']:.2f} nm^2, Nmob={sres[0]['Nmob']:5d}): t_pk={ta.mean():.3f}+/-{ta.std(ddof=1):.3f} GPa | u_pk={ua.mean():.4f}+/-{ua.std(ddof=1):.4f} nm")
for lbl, r in [("2x2", r2), ("4x4", r4)]:
    dt, du = 100*(r["t_pk_smooth_GPa"]/ta.mean()-1), 100*(r["u_pk_nm"]/ua.mean()-1)
    print(f"  300K {lbl} (     A={r['Area_nm2']:.2f} nm^2, Nmob={r['Nmob']:5d}): t_pk={r['t_pk_smooth_GPa']:.3f} GPa ({dt:+.2f}%) | u_pk={r['u_pk_nm']:.4f} nm ({du:+.2f}%)")
print(f"    0K 1x1 (1120 at., A=1.65 nm^2): t_pk={b0['t_peak_GPa']:.3f} GPa | u_pk={b0['u_peak_A']*0.1:.4f} nm | dE={b0.get('dE_end_Jm2', float('nan')):.4f} J/m^2")
print(f"    0K 2x2 (4480 at., A=6.61 nm^2): t_pk={t0[i0]:.3f} GPa ({100*(t0[i0]/b0['t_peak_GPa']-1):+.2f}%) | u_pk={u0[i0]:.4f} nm ({100*(u0[i0]/(b0['u_peak_A']*0.1)-1):+.2f}%) | dE={d0[-1,-1]:.4f} J/m^2")

out = {
    "seeds_300K_L5nm_10ms": {"runs": sres, "n": 5, "t_pk_mean_GPa": float(ta.mean()), "t_pk_std_GPa": float(ta.std(ddof=1)), "u_pk_mean_nm": float(ua.mean()), "u_pk_std_nm": float(ua.std(ddof=1))},
    "box_size_L5nm": {"T300K_2x2": r2, "T300K_4x4": r4, "T0K_2x2": {"t_pk_GPa": float(t0[i0]), "u_pk_nm": float(u0[i0]), "dE_end_Jm2": float(d0[-1,-1])}}
}
(BRIDGE_DIR / "md_verifications_summary.json").write_text(json.dumps(out, indent=2))
