"""Corre scripts Python do projeto e regista o tempo de execucao de cada um.

O enunciado pede, para cada resultado, o comando, o tempo de execucao e a maquina.
Este wrapper acrescenta uma linha por script a 05_python_bridge/python_timings.csv
(script, comando, tempo de parede em s, maquina, sistema, data), lida por make_execution_log.py.

Uso (na raiz do repositorio):
  python3 05_python_bridge/run_python_timed.py 05_python_bridge/compute_stats.py 05_python_bridge/make_figs_final_b.py
  python3 05_python_bridge/run_python_timed.py --all          # pipeline completo do README (Etapa 3)
  python3 05_python_bridge/run_python_timed.py --machine "Maquina A" ...
"""
import csv
import datetime as dt
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "05_python_bridge/python_timings.csv"

PIPELINE = [
    "05_python_bridge/analyze_czm_0K.py",
    "05_python_bridge/analyze_czm_300K.py",
    "05_python_bridge/analyze_czm_300K_seeds.py",
    "05_python_bridge/analyze_bars_0K.py",
    "05_python_bridge/analyze_bars_300K.py",
    "05_python_bridge/analyze_bars_300K_dt0p5.py",
    "05_python_bridge/analyze_md_verifications.py",
    "05_python_bridge/check_nve_drift.py",
    "05_python_bridge/compute_gci.py",
    "05_python_bridge/make_tabulated_law.py",
    "05_python_bridge/fracture_diagnostics.py",
    "05_python_bridge/compute_stats.py",
    "05_python_bridge/make_figs_final_a.py",
    "05_python_bridge/make_figs_final_b.py",
    "05_python_bridge/make_fig_tab_law.py",
    "05_python_bridge/make_figs_final_c.py",
]

args = sys.argv[1:]
machine = "Maquina A"
if "--machine" in args:
    i = args.index("--machine")
    machine = args[i + 1]
    del args[i:i + 2]
scripts = PIPELINE if args == ["--all"] else args
if not scripts:
    sys.exit(__doc__)

new = not CSV.exists()
with CSV.open("a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["script", "command", "wallclock_s", "status", "machine", "system", "date"])
    for s in scripts:
        if not (ROOT / s).exists():
            print(f"[saltado] {s} nao existe")
            continue
        cmd = f"python3 {s}"
        t = time.perf_counter()
        rc = subprocess.call([sys.executable, s], cwd=ROOT)
        el = time.perf_counter() - t
        st = "OK" if rc == 0 else f"ERRO({rc})"
        w.writerow([s, cmd, f"{el:.1f}", st, machine,
                    f"{platform.system()} {platform.release()} {platform.machine()} | Python {platform.python_version()}",
                    dt.datetime.now().isoformat(timespec="seconds")])
        f.flush()
        print(f">>> {s}: {st} em {el:.1f} s")
