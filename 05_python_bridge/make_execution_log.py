import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
lmp_rows, lmp_ver = [], "LAMMPS"
for fld in ["01_lammps_bulk", "02_lammps_gb_310", "03_lammps_czm_pull", "04_lammps_bars"]:
    for lg in sorted((ROOT / fld).glob("log.*")):
        txt = lg.read_text(errors="ignore")
        mw = re.findall(r"Total wall time:\s*([0-9:]+)", txt)
        mv = re.search(r"LAMMPS \(([^)]+)\)", txt)
        if mv: lmp_ver = mv.group(1)
        lmp_rows.append((fld, lg.name, mw[-1] if mw else "N/A"))

abq_rows = []
with (ROOT / "06_abaqus_bars/abaqus_timings.csv").open() as f:
    for r in csv.DictReader(f):
        abq_rows.append((r["job"], r["status"], float(r["cpu_sec"]), float(r["wallclock_sec"])))

L = [
    "# Registo de Execucao (Execution Log) - Projeto C1 Cu Sigma5(310)[001]", "",
    "## 1. Maquinas e Software", "",
    "| Componente | Maquina A (LAMMPS + Python) | Maquina B (Abaqus) |",
    "| :--- | :--- | :--- |",
    "| Sistema | MacBook Air (macOS 14.8.9, x86_64) | Desktop Windows 64-bit |",
    "| CPU / RAM | Intel Core i5 1.6 GHz / 8 GB | Intel Core i7-3667U 2.00 GHz / 8 GB |",
    f"| Software | LAMMPS ({lmp_ver}, `lmp_serial`); Python 3 | Abaqus/Standard 2023 (FlexNet IST) |", "",
    "## 2. Simulacoes LAMMPS (Maquina A)", "",
    "| Pasta | Log | Wallclock |", "| :--- | :--- | :---: |"
] + [f"| `{a}` | `{b}` | `{c}` |" for a, b, c in lmp_rows] + [
    "", "## 3. Simulacoes Abaqus/Standard 2023 (Maquina B)", "",
    "| Job | Estado | CPU (s) | Wallclock (s) |", "| :--- | :---: | :---: | :---: |"
] + [f"| `{j}` | `{s}` | {c:.1f} | {w:.1f} |" for j, s, c, w in abq_rows] + [
    "", f"**Total Abaqus ({len(abq_rows)} jobs):** CPU = {sum(c for _,_,c,_ in abq_rows if c>0)/60:.1f} min | Wallclock = {sum(w for _,_,_,w in abq_rows if w>0)/60:.1f} min.", ""
]
(ROOT / "EXECUTION_LOG.md").write_text("\n".join(L))
print(f"OK: EXECUTION_LOG.md ({len(lmp_rows)} LAMMPS + {len(abq_rows)} Abaqus)")
