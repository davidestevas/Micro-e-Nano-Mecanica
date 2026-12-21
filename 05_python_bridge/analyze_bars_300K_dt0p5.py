"""Barras a 300 K (10 m/s) com dt = 0.5 fs: sementes em L = 10 nm e intervalo de snap-back.

Novas corridas (04_lammps_bars/, ver run_novas_corridas_C1.sh):
  - L = 10 nm, 3 sementes:   bar300K_L10nm_v10ms_dt0p5{,_s2,_s3}.dat
  - L = 2, 3, 4 nm, semente 1: bar300K_L{2,3,4}nm_v10ms_dt0p5.dat
  - L = 5 nm (ja existente):  bar300K_L5nm_v10ms_dt0p5{,_s2,_s3}.dat

Para cada corrida calcula o pico (media movel de 15 linhas, como compute_stats.py)
e a maior queda da tracao suavizada entre duas linhas consecutivas de saida (0.05 ps) apos o pico.
Uma queda superior a DROP_FRAC * t_peak numa so linha e classificada como snap-back
abrupto (no relatorio: -0.48 GPa/linha em 2.04 nm = gradual; -2.40 GPa/linha em 5.09 nm = abrupto).

Escreve 05_python_bridge/bars_300K_dt0p5_summary.json.
Uso (na raiz do repositorio):  python3 05_python_bridge/analyze_bars_300K_dt0p5.py
"""
import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BARS = ROOT / "04_lammps_bars"
DROP_FRAC = 0.10


def mavg(y, w=15):
    p = w // 2
    return np.convolve(np.pad(y, (p, p), mode="edge"), np.ones(w) / w, mode="valid")[:len(y)]


def analyse(tag):
    f = BARS / f"bar300K_{tag}.dat"
    if not f.exists():
        return None
    a = np.loadtxt(f, comments="#")
    u, tn = a[:, 1], a[:, 2]
    s = mavg(tn)
    ip = int(np.argmax(s))
    drops = -np.diff(s[ip:])  # curva suavizada (15 linhas), como no relatorio
    j = int(np.argmax(drops))
    meta = BARS / f"bar300K_{tag}_meta.txt"
    Lmob0 = float(re.search(r"Lmob0=([0-9.\-]+)", meta.read_text()).group(1)) if meta.exists() else float("nan")
    return {
        "tag": tag, "Lmob0_nm": Lmob0 * 0.1,
        "t_peak_GPa": float(s[ip]), "u_peak_nm": float(u[ip] * 0.1),
        "max_drop_GPa_per_line": float(drops[j]), "u_at_max_drop_nm": float(u[ip + j + 1] * 0.1),
        "abrupt_snapback": bool(drops[j] > DROP_FRAC * s[ip]),
    }


def stats(v):
    v = np.asarray(v, float)
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else float("nan"), "n": int(len(v))}


out = {"drop_threshold_frac_of_peak": DROP_FRAC, "seeds": {}, "snapback_scan": []}

for L in (5, 10):
    runs = [r for r in (analyse(f"L{L}nm_v10ms_dt0p5{s}") for s in ("", "_s2", "_s3")) if r]
    if runs:
        out["seeds"][f"L{L}nm"] = {"runs": runs,
                                   "t_peak_GPa": stats([r["t_peak_GPa"] for r in runs]),
                                   "u_peak_nm": stats([r["u_peak_nm"] for r in runs])}
        s = out["seeds"][f"L{L}nm"]
        print(f"L = {L:2d} nm, dt = 0.5 fs, n = {s['t_peak_GPa']['n']}: "
              f"t_peak = {s['t_peak_GPa']['mean']:.3f} +- {s['t_peak_GPa']['sd']:.3f} GPa | "
              f"u_peak = {s['u_peak_nm']['mean']:.4f} +- {s['u_peak_nm']['sd']:.4f} nm")

print("\nVarrimento de snap-back (semente 1, dt = 0.5 fs):")
print(f"{'L (nm)':>7} {'Lmob0 (nm)':>10} {'t_peak':>8} {'u_peak':>8} {'queda max (GPa/linha)':>22} {'% pico':>7} {'abrupto':>8}")
for L in (2, 3, 4, 5):
    r = analyse(f"L{L}nm_v10ms_dt0p5")
    if r is None:
        print(f"{L:7d}   (sem dados)")
        continue
    out["snapback_scan"].append(r)
    print(f"{L:7d} {r['Lmob0_nm']:10.3f} {r['t_peak_GPa']:8.3f} {r['u_peak_nm']:8.4f} "
          f"{r['max_drop_GPa_per_line']:22.3f} {100*r['max_drop_GPa_per_line']/r['t_peak_GPa']:7.1f} "
          f"{'SIM' if r['abrupt_snapback'] else 'NAO':>8}")

scan = out["snapback_scan"]
for a, b in zip(scan, scan[1:]):
    if not a["abrupt_snapback"] and b["abrupt_snapback"]:
        out["L_snap_bracket_nm"] = [a["Lmob0_nm"], b["Lmob0_nm"]]
        print(f"\nIntervalo de snap-back MD 300 K (dt = 0.5 fs): {a['Lmob0_nm']:.2f} < L_snap < {b['Lmob0_nm']:.2f} nm")
        break

(ROOT / "05_python_bridge/bars_300K_dt0p5_summary.json").write_text(json.dumps(out, indent=2))
print("Escrito 05_python_bridge/bars_300K_dt0p5_summary.json")
