import csv, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
ABQ_DIR, BRIDGE_DIR = ROOT / "06_abaqus_bars", ROOT / "05_python_bridge"

summary = {}
with (ABQ_DIR / "abaqus_summary.csv").open() as f:
    for row in csv.DictReader(f):
        summary[row["job"]] = {k: (float(v) if k not in ("job", "snap_back") else v) for k, v in row.items()}

def gci_const_r(f3, f2, f1, r=2.0, Fs=1.25):
    e32, e21 = f3 - f2, f2 - f1
    p = float(np.log(abs(e32 / e21)) / np.log(r))
    rp = r ** p
    f_ext = float(f1 + (f1 - f2) / (rp - 1.0)) if p > 0 else float("nan")
    ea21 = abs((f1 - f2) / f1) * 100.0
    ea32 = abs((f2 - f3) / f2) * 100.0
    gci21 = float(Fs * ea21 / (rp - 1.0)) if p > 0 else float("nan")
    gci32 = float(Fs * ea32 / (rp - 1.0)) if p > 0 else float("nan")
    asymp = float(gci32 / (rp * gci21)) if (p > 0 and gci21 > 0) else float("nan")
    return {"f3_M1": f3, "f2_M2": f2, "f1_M3": f1, "r": r, "Fs": Fs,
            "p_obs": p, "f_ext": f_ext, "ea21_pct": ea21, "ea32_pct": ea32,
            "GCI21_pct": gci21, "GCI32_pct": gci32, "asymp_ratio": asymp,
            "GCI21_p2_pct": float(Fs * ea21 / (r**2 - 1.0))}

results = {}
print("=== GCI (r = 2.0 CONSTANTE, h = 0.50 / 0.25 / 0.125 nm) ===")
for fam, pre, flds in [
    ("pbc_r2",  "gci_pbc_r2",  ["u_pk_nm", "t_pk_GPa", "recuo_nm", "G_dmd_Jm2"]),
    ("free_r2", "gci_free_r2", ["u_pk_nm", "t_pk_GPa"]),
]:
    results[fam] = {}
    print(f"\n--- {fam} ---")
    for fld in flds:
        res = gci_const_r(summary[f"{pre}_M1"][fld], summary[f"{pre}_M2"][fld], summary[f"{pre}_M3"][fld])
        results[fam][fld] = res
        print(f"  {fld:<10s} | M1={res['f3_M1']:.5f}, M2={res['f2_M2']:.5f}, M3={res['f1_M3']:.5f} | p={res['p_obs']:6.2f} | f_ext={res['f_ext']:.5f} | GCI21={res['GCI21_pct']:.4f}% | asymp={res['asymp_ratio']:.4f}")

(BRIDGE_DIR / "gci_r2_summary.json").write_text(json.dumps(results, indent=2))
