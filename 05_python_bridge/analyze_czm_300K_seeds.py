"""Lei coesiva a 300 K (10 m/s): estatistica por semente e convergencia em dt.

Le os pulls curtos de 03_lammps_czm_pull/ para dois grupos de 3 sementes
  dt1p0 : v10ms, v10ms_s2, v10ms_s3                  (dt = 1.0 fs, ja existentes)
  dt0p5 : v10ms_dt0p5, v10ms_dt0p5_s2, v10ms_dt0p5_s3 (dt = 0.5 fs, novas corridas)
e aplica a mesma calibracao de analyze_czm_300K.py (media movel de 15 pontos,
G_c = integral de T_n d(delta), K0 por ajuste linear entre 10% e 55% do pico).

Escreve 05_python_bridge/czm_300K_seeds_summary.json com:
  - valores por semente, media e desvio padrao (ddof=1) de t0, G_c e K0 por grupo;
  - a diferenca entre grupos em unidades do desvio padrao combinado;
  - "fe_calibration": parametros medios a usar no Abaqus (grupo dt0p5 se existir,
    senao dt1p0), lidos por 06_abaqus_bars/make_300K_mean_and_tab.py.

Uso (na raiz do repositorio):  python3 05_python_bridge/analyze_czm_300K_seeds.py
"""
import json
import re
from pathlib import Path

import numpy as np

trapz = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

ROOT = Path(__file__).resolve().parents[1]
PULL_DIR = ROOT / "03_lammps_czm_pull"
BRIDGE_DIR = ROOT / "05_python_bridge"

elast = json.loads((BRIDGE_DIR / "cu_elastic_summary.json").read_text())
M_300K = elast["T_300K"]["M_free_shear_310_GPa"]

GROUPS = {
    "dt1p0": ["v10ms", "v10ms_s2", "v10ms_s3"],
    "dt0p5": ["v10ms_dt0p5", "v10ms_dt0p5_s2", "v10ms_dt0p5_s3"],
}


def moving_avg(y, win=15):
    pad = win // 2
    yp = np.pad(y, (pad, pad), mode="edge")
    return np.convolve(yp, np.ones(win) / win, mode="valid")[:len(y)]


def calibrate(vtag, win=15):
    meta = (PULL_DIR / f"pull300K_{vtag}_meta.txt").read_text()
    Lmob0 = float(re.search(r"Lmob0=([0-9.\-]+)", meta).group(1))
    d = np.loadtxt(PULL_DIR / f"pull300K_{vtag}.dat", comments="#")
    u, tn = d[:, 1], d[:, 2]
    tn_s = moving_avg(tn, win)
    delta = u - tn * Lmob0 / M_300K
    delta_s = u - tn_s * Lmob0 / M_300K
    idx_pk = int(np.argmax(tn_s))
    t0 = float(tn_s[idx_pk])
    Gc = float(trapz(tn, delta) * 0.1)  # GPa*A -> J/m^2
    mask = (np.arange(len(tn_s)) < idx_pk) & (tn_s >= 0.10 * t0) & (tn_s <= 0.55 * t0)
    K0_A = float(np.polyfit(delta_s[mask], tn_s[mask], 1)[0])  # GPa/A
    # declive maximo de amolecimento (curva suavizada, apos o pico)
    dd = np.diff(delta_s[idx_pk:])
    dt_ = np.diff(tn_s[idx_pk:])
    ok = dd > 1e-3
    Ks_max_A = float(np.max(-dt_[ok] / dd[ok])) if np.any(ok) else float("nan")
    return {
        "vtag": vtag, "Lmob0_A": Lmob0, "t0_GPa": t0, "Gc_Jm2": Gc,
        "K0_GPa_per_nm": K0_A * 10.0, "d_peak_nm": float(delta_s[idx_pk]) * 0.1,
        "Ks_max_GPa_per_nm": Ks_max_A * 10.0,
    }


def stats(vals):
    a = np.asarray(vals, dtype=float)
    return {"mean": float(a.mean()), "sd": float(a.std(ddof=1)) if len(a) > 1 else float("nan"), "n": int(len(a))}


out = {"M_300K_GPa": M_300K, "groups": {}}
for g, tags in GROUPS.items():
    runs = [calibrate(t) for t in tags if (PULL_DIR / f"pull300K_{t}.dat").exists()]
    if not runs:
        print(f"[{g}] sem dados (corridas ainda nao feitas)")
        continue
    out["groups"][g] = {
        "runs": runs,
        "t0_GPa": stats([r["t0_GPa"] for r in runs]),
        "Gc_Jm2": stats([r["Gc_Jm2"] for r in runs]),
        "K0_GPa_per_nm": stats([r["K0_GPa_per_nm"] for r in runs]),
        "d_peak_nm": stats([r["d_peak_nm"] for r in runs]),
    }
    print(f"[{g}] n = {len(runs)}")
    for r in runs:
        print(f"   {r['vtag']:<18} t0 = {r['t0_GPa']:6.3f} GPa | Gc = {r['Gc_Jm2']:6.3f} J/m^2 | "
              f"K0 = {r['K0_GPa_per_nm']:6.1f} GPa/nm | Ks,max = {r['Ks_max_GPa_per_nm']:6.1f} GPa/nm")
    s = out["groups"][g]
    print(f"   media +- SD: t0 = {s['t0_GPa']['mean']:.3f} +- {s['t0_GPa']['sd']:.3f} GPa | "
          f"Gc = {s['Gc_Jm2']['mean']:.3f} +- {s['Gc_Jm2']['sd']:.3f} J/m^2")

if "dt1p0" in out["groups"] and "dt0p5" in out["groups"]:
    cmp_ = {}
    for q in ("t0_GPa", "Gc_Jm2", "d_peak_nm"):
        a, b = out["groups"]["dt1p0"][q], out["groups"]["dt0p5"][q]
        sd_comb = np.sqrt(0.5 * (a["sd"] ** 2 + b["sd"] ** 2))
        cmp_[q] = {"rel_change_pct": 100.0 * (b["mean"] / a["mean"] - 1.0),
                   "diff_in_sd": float((b["mean"] - a["mean"]) / sd_comb) if sd_comb > 0 else float("nan")}
    out["dt_convergence"] = cmp_
    print("Convergencia em dt (0.5 vs 1.0 fs):",
          ", ".join(f"{k}: {v['rel_change_pct']:+.1f}% ({v['diff_in_sd']:+.1f} SD)" for k, v in cmp_.items()))

ref = "dt0p5" if "dt0p5" in out["groups"] else "dt1p0"
if ref in out["groups"]:
    s = out["groups"][ref]
    t0, Gc, K0 = s["t0_GPa"]["mean"], s["Gc_Jm2"]["mean"], s["K0_GPa_per_nm"]["mean"]
    out["fe_calibration"] = {
        "source_group": ref, "t0_GPa": t0, "Gc_Jm2": Gc, "Kn_bil_GPa_per_nm": K0,
        "d0_bil_nm": t0 / K0, "df_bil_nm": 2.0 * Gc / t0,
        "dc_xn_nm": Gc / (np.e * t0),
        "L_snap_xn_PBC_nm": M_300K * Gc / t0 ** 2,
        "L_snap_bil_sharp_PBC_nm": M_300K * (2.0 * Gc / t0 - t0 / K0) / t0,
    }
    print(f"Calibracao FE ({ref}): t0 = {t0:.3f} GPa | Gc = {Gc:.4f} J/m^2 | Kn = {K0:.1f} GPa/nm | "
          f"L_snap XN = {out['fe_calibration']['L_snap_xn_PBC_nm']:.3f} nm")

(BRIDGE_DIR / "czm_300K_seeds_summary.json").write_text(json.dumps(out, indent=2))
print("Escrito 05_python_bridge/czm_300K_seeds_summary.json")
