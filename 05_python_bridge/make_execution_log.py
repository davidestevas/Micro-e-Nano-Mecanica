import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def lmp_cmd(fld, name):
    s = name.replace("log.", "")
    if fld in ("01_lammps_bulk", "02_lammps_gb_310"):
        return f"lmp_serial -in in.{s} -log {name}"
    if s in ("gb_eq_300K", "gb_eq_300K_v2"):
        return f"lmp_serial -in in.cu_{s} -log {name}"
    m = re.match(r"pull0K_Hmob(\d+)", s)
    if m: return f"lmp_serial -var Hmob {int(m.group(1))} -in in.cu_pull_0K -log {name}"
    if s == "pull300K_v10ms": return f"lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var tag v10ms -in in.cu_pull_300K -log {name}"
    if s == "pull300K_v1ms":  return f"lmp_serial -var vel 0.01 -var nsteps 1000000 -var ave_n 500 -var tag v1ms -in in.cu_pull_300K -log {name}"
    map0 = {
        "bar0K_L2nm":  "-var Lnm 2 -var du 0.02 -var nsteps 400 -var dskip 50 -in in.bar_0K_pull",
        "bar0K_L5nm":  "-var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull",
        "bar0K_L10nm": "-var Lnm 10 -var du 0.02 -var nsteps 750 -var dskip 75 -in in.bar_0K_pull",
        "bar0K_L20nm": "-var Lnm 20 -var du 0.04 -var nsteps 600 -var dskip 60 -in in.bar_0K_pull",
        "bar0K_L40nm": "-var Lnm 40 -var du 0.05 -var nsteps 840 -var dskip 84 -in in.bar_0K_pull",
        "bar0K_L20nm_cont": "-var Lnm 20 -var u0 24.0 -var dE0 22.0653 -var du 0.05 -var nsteps 120 -var dskip 20 -in in.bar_0K_cont",
        "bar0K_L40nm_cont": "-var Lnm 40 -var u0 42.0 -var dE0 34.9780 -var du 0.10 -var nsteps 150 -var dskip 25 -in in.bar_0K_cont",
        "bar0K_L5nm_2x2":   "-var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull_2x2",
        "bar300K_L5nm_v10ms":    "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s2": "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 918273 -var tag L5nm_v10ms_s2 -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s3": "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 135791 -var tag L5nm_v10ms_s3 -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s4": "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 246802 -var tag L5nm_v10ms_s4 -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s5": "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 774411 -var tag L5nm_v10ms_s5 -in in.bar_300K_pull",
        "bar300K_L5nm_v1ms":     "-var Lnm 5 -var vel 0.01 -var nsteps 1200000 -var ave_n 500 -var seed 492845 -var tag L5nm_v1ms -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_2x2":"-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_2x2 -in in.bar_300K_pull_2x2",
        "bar300K_L5nm_v10ms_4x4":"-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_4x4 -in in.bar_300K_pull_4x4",
        "bar300K_L5nm_v10ms_dt0p5":"-var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 492845 -var tag L5nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5",
        "bar300K_L10nm_v10ms":   "-var Lnm 10 -var vel 0.10 -var nsteps 180000 -var ave_n 50 -var seed 492845 -var tag L10nm_v10ms -in in.bar_300K_pull",
        "bar300K_L20nm_v10ms":   "-var Lnm 20 -var vel 0.10 -var nsteps 280000 -var ave_n 100 -var seed 492845 -var tag L20nm_v10ms -in in.bar_300K_pull",
        "bar300K_L20nm_cont":    "-var Lnm 20 -var nsteps 105000 -var ave_n 100 -in in.bar_300K_cont",
        "bar300K_L40nm_v10ms":   "-var Lnm 40 -var vel 0.10 -var nsteps 480000 -var ave_n 150 -var seed 492845 -var tag L40nm_v10ms -in in.bar_300K_pull",
        "bar300K_L40nm_cont":    "-var Lnm 40 -var nsteps 150000 -var ave_n 150 -in in.bar_300K_cont",
    }
    return f"lmp_serial {map0.get(s, s)} -log {name}"

lmp_rows, lmp_ver = [], "LAMMPS"
for fld in ["01_lammps_bulk", "02_lammps_gb_310", "03_lammps_czm_pull", "04_lammps_bars"]:
    for lg in sorted((ROOT/fld).glob("log.*")):
        txt = lg.read_text(errors="ignore")
        mw = re.findall(r"Total wall time:\s*([0-9:]+)", txt)
        mv = re.search(r"LAMMPS \(([^)]+)\)", txt)
        if mv: lmp_ver = mv.group(1)
        lmp_rows.append((fld, lg.name, lmp_cmd(fld, lg.name), mw[-1] if mw else "N/A"))

superseded = {"gci_pbc_M1", "gci_pbc_M3", "gci_free_M1", "gci_free_M2", "gci_free_M3"}
abq_rows = []
with (ROOT/"06_abaqus_bars/abaqus_timings.csv").open() as f:
    for r in csv.DictReader(f):
        j, st = r["job"], r["status"]
        if j in superseded: st += " (substituido por gci_*_r2_M*)"
        elif j in ("gci_free_r2_M1", "gci_free_r2_M2"): st += " (GCI usa pico; pos-pico fora de G_dmd)"
        elif j == "bar0K_L40nm_bilin": st = "INCOMPLETE (nao convergiu no pico)"
        abq_rows.append((j, f"abaqus job={j} interactive ask_delete=OFF", st, float(r["cpu_sec"]), float(r["wallclock_sec"])))

L = [
    "# Registo de Execucao (Execution Log) - Projeto C1 Cu Sigma5(310)[001]", "",
    "## 1. Maquinas e Software", "",
    "| Componente | Maquina A (LAMMPS + Python) | Maquina B (Abaqus/Standard) |",
    "| :--- | :--- | :--- |",
    "| Sistema | MacBook Air (macOS 14.8.9, x86_64) | Desktop Windows 64-bit |",
    "| CPU / RAM | Intel Core i5 1.6 GHz / 8 GB | Intel Core i7-3667U 2.00 GHz / 8 GB |",
    f"| Software | LAMMPS ({lmp_ver}, `lmp_serial`); Python 3 | Abaqus/Standard 2023 (FlexNet IST) |", "",
    "## 2. Simulacoes LAMMPS (Maquina A)", "",
    "| Pasta | Log | Comando | Wallclock |", "| :--- | :--- | :--- | :---: |"
] + [f"| `{a}` | `{b}` | `{c}` | `{w}` |" for a, b, c, w in lmp_rows] + [
    "", "## 3. Simulacoes Abaqus/Standard 2023 (Maquina B)", "",
    "| Job | Comando | Estado / Nota | CPU (s) | Wallclock (s) |", "| :--- | :--- | :--- | :---: | :---: |"
] + [f"| `{j}` | `{cmd}` | {st} | {c:.1f} | {w:.1f} |" for j, cmd, st, c, w in abq_rows] + [
    "", f"**Total Abaqus ({len(abq_rows)} jobs):** CPU = {sum(c for _,_,_,c,_ in abq_rows if c>0)/60:.1f} min | Wallclock = {sum(w for _,_,_,_,w in abq_rows if w>0)/60:.1f} min.", ""
]
(ROOT/"EXECUTION_LOG.md").write_text("\n".join(L))
print(f"OK: EXECUTION_LOG.md ({len(lmp_rows)} LAMMPS + {len(abq_rows)} Abaqus)")
