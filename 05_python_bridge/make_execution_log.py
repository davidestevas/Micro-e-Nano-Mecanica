import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def lmp_cmd(fld, name):
    s = name.replace("log.", "")
    if fld in ("01_lammps_bulk", "02_lammps_gb_310"):
        return f"lmp_serial -in in.{s} -log {name}"
    if s in ("gb_eq_300K", "gb_eq_300K_v2"):
        return f"lmp_serial -in in.cu_{s} -log {name}"
    if s == "gb_eq_300K_s2":
        return f"lmp_serial -var seed 918273 -var stag s2 -in in.cu_gb_eq_300K_seed -log {name}"
    if s == "gb_eq_300K_s3":
        return f"lmp_serial -var seed 135791 -var stag s3 -in in.cu_gb_eq_300K_seed -log {name}"
    m = re.match(r"pull0K_Hmob(\d+(?:p\d+)?)$", s)
    if m:
        raw = m.group(1)
        zmob = float(raw.replace("p", ".")) / 2.0
        return f"lmp_serial -var zmob {zmob:g} -var tag Hmob{raw} -in in.cu_pull_0K -log {name}"
    if s == "pull300K_v10ms":
        return f"lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var vtag v10ms -in in.cu_pull_300K -log {name}"
    if s == "pull300K_v10ms_s2":
        return f"lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var stag s2 -var vtag v10ms_s2 -in in.cu_pull_300K_seed -log {name}"
    if s == "pull300K_v10ms_s3":
        return f"lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var stag s3 -var vtag v10ms_s3 -in in.cu_pull_300K_seed -log {name}"
    m = re.match(r"pull300K_v10ms_dt0p5(_s[23])?$", s)
    if m:
        stag = {None: "v2", "_s2": "s2", "_s3": "s3"}[m.group(1)]
        return f"lmp_serial -var vel 0.10 -var nsteps 200000 -var ave_n 100 -var stag {stag} -var vtag {s.replace('pull300K_', '')} -in in.cu_pull_300K_dt0p5 -log {name}"
    m = re.match(r"bar0K_relax_L(\d+)nm$", s)
    if m:
        return f"lmp_serial -var Lnm {m.group(1)} -in in.bar_0K_relax -log {name}"
    m = re.match(r"bar300K_L(\d+)nm_v10ms_dt0p5(_s[23])?$", s)
    if m and s not in ("bar300K_L5nm_v10ms_dt0p5", "bar300K_L5nm_v10ms_dt0p5_s2", "bar300K_L5nm_v10ms_dt0p5_s3"):
        Lnm = int(m.group(1))
        seed = {None: 492845, "_s2": 918273, "_s3": 135791}[m.group(2)]
        nsteps = {2: 160000, 3: 180000, 4: 200000, 10: 360000}[Lnm]
        return (f"lmp_serial -var Lnm {Lnm} -var vel 0.10 -var nsteps {nsteps} -var ave_n 100 -var seed {seed} "
                f"-var tag {s.replace('bar300K_', '')} -in in.bar_300K_pull_dt0p5 -log {name}")
    if s == "pull300K_v1ms":
        return f"lmp_serial -var vel 0.01 -var nsteps 1000000 -var ave_n 500 -var vtag v1ms -in in.cu_pull_300K -log {name}"
    map0 = {
        "bar0K_L2nm":  "-var Lnm 2 -var du 0.02 -var nsteps 400 -var dskip 50 -in in.bar_0K_pull",
        "bar0K_L5nm":  "-var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull",
        "bar0K_L10nm": "-var Lnm 10 -var du 0.02 -var nsteps 750 -var dskip 75 -in in.bar_0K_pull",
        "bar0K_L20nm": "-var Lnm 20 -var du 0.04 -var nsteps 600 -var dskip 60 -in in.bar_0K_pull",
        "bar0K_L40nm": "-var Lnm 40 -var du 0.05 -var nsteps 840 -var dskip 84 -in in.bar_0K_pull",
        "bar0K_L20nm_cont": "-var Lnm 20 -var u0 24.0 -var dE0 22.0653 -var du 0.05 -var nsteps 120 -var dskip 20 -in in.bar_0K_cont",
        "bar0K_L40nm_cont": "-var Lnm 40 -var u0 42.0 -var dE0 34.9780 -var du 0.10 -var nsteps 150 -var dskip 25 -in in.bar_0K_cont",
        "bar0K_L5nm_2x2":   "-var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull_2x2",
        "bar300K_L2nm_v10ms":       "-var Lnm 2 -var vel 0.10 -var nsteps 80000 -var ave_n 50 -var seed 492845 -var tag L2nm_v10ms -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms":       "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s2":    "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 918273 -var tag L5nm_v10ms_s2 -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s3":    "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 135791 -var tag L5nm_v10ms_s3 -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s4":    "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 246802 -var tag L5nm_v10ms_s4 -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_s5":    "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 774411 -var tag L5nm_v10ms_s5 -in in.bar_300K_pull",
        "bar300K_L5nm_v1ms":        "-var Lnm 5 -var vel 0.01 -var nsteps 1200000 -var ave_n 500 -var seed 492845 -var tag L5nm_v1ms -in in.bar_300K_pull",
        "bar300K_L5nm_v10ms_2x2":   "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_2x2 -in in.bar_300K_pull_2x2",
        "bar300K_L5nm_v10ms_4x4":   "-var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_4x4 -in in.bar_300K_pull_4x4",
        "bar300K_L5nm_v10ms_dt0p5":    "-var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 492845 -var tag L5nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5",
        "bar300K_L5nm_v10ms_dt0p5_s2": "-var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 918273 -var tag L5nm_v10ms_dt0p5_s2 -in in.bar_300K_pull_dt0p5",
        "bar300K_L5nm_v10ms_dt0p5_s3": "-var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 135791 -var tag L5nm_v10ms_dt0p5_s3 -in in.bar_300K_pull_dt0p5",
        "bar300K_L5nm_v10ms_dt0p25":    "-var Lnm 5 -var vel 0.10 -var nsteps 420000 -var ave_n 200 -var seed 492845 -var tag L5nm_v10ms_dt0p25 -in in.bar_300K_pull_dt0p25",
        "bar300K_L5nm_v10ms_dt0p25_s2": "-var Lnm 5 -var vel 0.10 -var nsteps 420000 -var ave_n 200 -var seed 918273 -var tag L5nm_v10ms_dt0p25_s2 -in in.bar_300K_pull_dt0p25",
        "bar300K_L5nm_v10ms_dt0p25_s3": "-var Lnm 5 -var vel 0.10 -var nsteps 420000 -var ave_n 200 -var seed 135791 -var tag L5nm_v10ms_dt0p25_s3 -in in.bar_300K_pull_dt0p25",
        "bar300K_L10nm_v10ms":      "-var Lnm 10 -var vel 0.10 -var nsteps 180000 -var ave_n 50 -var seed 492845 -var tag L10nm_v10ms -in in.bar_300K_pull",
        "bar300K_L20nm_v10ms":      "-var Lnm 20 -var vel 0.10 -var nsteps 280000 -var ave_n 100 -var seed 492845 -var tag L20nm_v10ms -in in.bar_300K_pull",
        "bar300K_L20nm_cont":       "-var Lnm 20 -var nsteps 105000 -var ave_n 100 -in in.bar_300K_cont",
        "bar300K_L40nm_v10ms":      "-var Lnm 40 -var vel 0.10 -var nsteps 480000 -var ave_n 150 -var seed 492845 -var tag L40nm_v10ms -in in.bar_300K_pull",
        "bar300K_L40nm_cont":       "-var Lnm 40 -var nsteps 150000 -var ave_n 150 -in in.bar_300K_cont",
    }
    return f"lmp_serial {map0.get(s, s)} -log {name}"

lmp_rows, lmp_ver = [], "LAMMPS"
for fld in ["01_lammps_bulk", "02_lammps_gb_310", "03_lammps_czm_pull", "04_lammps_bars"]:
    for lg in sorted((ROOT / fld).glob("log.*")):
        if lg.name == "log.pull0K_":
            continue
        txt = lg.read_text(errors="ignore")
        mw = re.findall(r"Total wall time:\s*([0-9:]+)", txt)
        mv = re.search(r"LAMMPS \(([^)]+)\)", txt)
        if mv:
            lmp_ver = mv.group(1)
        lmp_rows.append((fld, lg.name, lmp_cmd(fld, lg.name), mw[-1] if mw else "N/A"))

superseded = {"gci_pbc_M1", "gci_pbc_M3", "gci_free_M1", "gci_free_M2", "gci_free_M3"}
abq_base = []
with (ROOT / "06_abaqus_bars/abaqus_timings.csv").open() as f:
    for r in csv.DictReader(f):
        j, st = r["job"], r["status"]
        if j in superseded:
            st += " (substituido por gci_*_r2_M*)"
        elif j in ("gci_free_r2_M1", "gci_free_r2_M2"):
            st += " (GCI usa pico; pos-pico fora de G_dmd)"
        elif j == "bar0K_L40nm_bilin":
            st = "INCOMPLETE (nao convergiu no pico)"
        abq_base.append((j, f"abaqus job={j} input={j}.inp interactive ask_delete=OFF", st, float(r["cpu_sec"]), float(r["wallclock_sec"])))

# Tempos reais (JOB TIME SUMMARY do .msg) de todos os jobs, se extract_timings.py ja tiver sido corrido
# com "abaqus python extract_timings.py abaqus_timings_all.csv": substituem os tempos de pre.exe acima.
msg_all = {}
all_csv = ROOT / "06_abaqus_bars/abaqus_timings_all.csv"
if all_csv.exists():
    with all_csv.open() as f:
        for r in csv.DictReader(f):
            msg_all[r["job"]] = (float(r["cpu_s"]), float(r["wallclock_s"]))
base_src = "tempos de `pre.exe` no `.dat`"
if msg_all:
    abq_base = [(j, cmd, st, *msg_all.get(j, (c, w))) for j, cmd, st, c, w in abq_base]
    n_real = sum(1 for j, *_ in abq_base if j in msg_all)
    base_src = f"tempos reais de `standard.exe` (.msg) em {n_real} de {len(abq_base)} jobs"

# Jobs novos (run_novas_abaqus.ps1): tempo de parede medido pelo PowerShell + .msg se existir
abq_ps = []
ps_csv = ROOT / "06_abaqus_bars/abaqus_wallclock_ps.csv"
if ps_csv.exists():
    with ps_csv.open() as f:
        for r in csv.DictReader(f):
            j = r["job"]
            c = msg_all.get(j, (float("nan"), None))[0]
            abq_ps = [x for x in abq_ps if x[0] != j]  # fica so a ultima corrida de cada job
            abq_ps.append((j, f"abaqus job={j} interactive ask_delete=OFF", r["status"], c, float(r["wallclock_s"])))

# Scripts Python com tempo medido (run_python_timed.py); fica a ultima execucao de cada script
py_timed = {}
pt_csv = ROOT / "05_python_bridge/python_timings.csv"
if pt_csv.exists():
    with pt_csv.open() as f:
        for r in csv.DictReader(f):
            py_timed[r["script"]] = r

abq_new = []
new_csv = ROOT / "06_abaqus_bars/abaqus_timings_new.csv"
if new_csv.exists():
    with new_csv.open() as f:
        for r in csv.DictReader(f):
            j = r["job"]
            if "nlgeom" in j:
                note = "COMPLETED (NLGEOM=YES sensitivity, .msg)"
            elif j.startswith("bar0K_"):
                note = "COMPLETED (0 K tight L_snap bracket, .msg)"
            else:
                note = "COMPLETED (300 K tight L_snap bracket, .msg)"
            abq_new.append((j, f"abaqus job={j} input={j}.inp interactive ask_delete=OFF", note, float(r["cpu_s"]), float(r["wallclock_s"])))

py_rows = [
    ("05_python_bridge/analyze_elastic_300K.py", "Maquina A", "Cij a 300 K com erro padrao por blocos -> cu_elastic_summary.json"),
    ("05_python_bridge/analyze_npt_300K.py", "Maquina A", "Parametro de rede a(300 K) do NPT"),
    ("05_python_bridge/analyze_gb_grid.py", "Maquina A", "Minimo de gamma_GB na grelha 10x10 x 4 cortes"),
    ("05_python_bridge/check_nve_drift.py", "Maquina A", "Deriva de energia NVE a dt = 1.0 e 0.5 fs"),
    ("05_python_bridge/analyze_czm_0K.py", "Maquina A", "Lei coesiva 0 K (varrimento de L_mob) -> czm_0K_params.json"),
    ("05_python_bridge/analyze_bars_0K.py", "Maquina A", "Barras 0 K (pico, snap-back, energia) -> bars_0K_summary.json"),
    ("05_python_bridge/analyze_bars_300K.py", "Maquina A", "Barras 300 K -> bars_300K_summary.json"),
    ("05_python_bridge/analyze_md_verifications.py", "Maquina A", "5 sementes, seccoes 2x2/4x4 -> md_verifications_summary.json"),
    ("05_python_bridge/compute_gci.py", "Maquina A", "GCI de Roache (r = 2) -> gci_r2_summary.json"),
    ("05_python_bridge/analyze_czm_300K.py", "Maquina A", "Calibracao CZM 300 K (1 e 10 m/s) -> czm_300K_params.json"),
    ("05_python_bridge/fracture_diagnostics.py", "Maquina A", "Contagem atomos transferidos, gaps 3D finais e exportacao OVITO -> fracture_diagnostics_summary.json"),
    ("05_python_bridge/compute_stats.py", "Maquina A", "Estatisticas centralizadas (bulk [310], 3 sementes CZM/dt, pooled dt<=0.5 fs, area, fillet L_snap) -> all_computed_stats.json"),
    ("05_python_bridge/make_figs_final_a.py", "Maquina A", "Gera fig01_system_and_sdeg.pdf e fig06_ovito_mechanisms.pdf"),
    ("05_python_bridge/make_figs_final_b.py", "Maquina A", "Gera fig02_czm_laws.pdf, fig03_abaqus_snapback.pdf e fig04_lammps_vs_abaqus_bars.pdf"),
    ("05_python_bridge/make_figs_final_c.py", "Maquina A", "Gera fig05_anharmonicity_and_rate.pdf e fig07_gci_mesh_convergence.pdf"),
    ("06_abaqus_bars/make_extra_abaqus.py", "Maquina B", "Gera .inp de NLGEOM=YES (L=5,20 nm) e brackets 0 K (1.4-1.6 XN; 2.6-2.8 Bilin)"),
    ("06_abaqus_bars/make_bracket_300K.py", "Maquina B", "Gera .inp de brackets 300 K (2.1-2.3 XN; 3.7-3.9 Bilin)"),
    ("06_abaqus_bars/extract_new_history.py", "Maquina B", "Extrai curvas Riks completas (RP U3 + LPF) para os 8 jobs 0 K/NLGEOM"),
    ("06_abaqus_bars/extract_bracket_300K.py", "Maquina B", "Extrai curvas Riks completas (RP U3 + LPF) para os 6 jobs bracket 300 K"),
    ("06_abaqus_bars/extract_extra_abaqus.py", "Maquina B", "Exporta contorno SDEG da malha M3 livre -> sdeg_free_M3.json"),
    ("06_abaqus_bars/extract_timings.py", "Maquina B", "Extrai JOB TIME SUMMARY (.msg, notacao cientifica) -> abaqus_timings_new.csv"),
    ("05_python_bridge/make_execution_log.py", "Maquina A", "Regenera este ficheiro EXECUTION_LOG.md a partir dos logs reais"),
    ("05_python_bridge/analyze_czm_300K_seeds.py", "Maquina A", "Lei 300 K por semente, dt = 1.0 vs 0.5 fs, calibracao media para o FE -> czm_300K_seeds_summary.json"),
    ("05_python_bridge/analyze_bars_300K_dt0p5.py", "Maquina A", "Barras 300 K a dt = 0.5 fs: 3 sementes em L = 10 nm e intervalo de snap-back L = 2-5 nm -> bars_300K_dt0p5_summary.json"),
    ("05_python_bridge/make_fig_tab_law.py", "Maquina A", "Gera fig08_tabulated_law.pdf (lei tabelada: leis, Riks em torno de L_snap, barras a 0 K)"),
    ("05_python_bridge/make_tabulated_law.py", "Maquina A", "Lei coesiva tabelada a partir da curva MD a 0 K -> 06_abaqus_bars/czm_tab_0K.json"),
    ("05_python_bridge/run_python_timed.py", "Maquina A", "Corre scripts e regista tempo e maquina -> python_timings.csv"),
    ("06_abaqus_bars/make_300K_mean_and_tab.py", "Maquina B", "Gera .inp 300 K (media de 3 sementes) e 0 K (lei tabelada) -> jobs_300K_mean_and_tab.txt"),
]

# Mapa resultado -> comando (o enunciado pede, para cada resultado, o comando que o produziu)
result_map = [
    ("Tabela 3.1 (Cij, a, gamma_s, gamma_GB)", "`python3 05_python_bridge/analyze_elastic_300K.py`; `python3 05_python_bridge/analyze_gb_grid.py`", "log.cu_bulk_0K, log.cu_elastic_300K, log.cu_c44_300K, log.cu_npt_300K, gb310_grid_400.csv, surf310_summary.csv"),
    ("Tabela 3.2 e fig02_czm_laws.pdf (leis coesivas)", "`python3 05_python_bridge/analyze_czm_0K.py`; `python3 05_python_bridge/analyze_czm_300K.py`; `python3 05_python_bridge/analyze_czm_300K_seeds.py`; `python3 05_python_bridge/make_figs_final_b.py`", "pull0K_Hmob*.dat, pull300K_*.dat"),
    ("Tabela 3.3 e fig03_abaqus_snapback.pdf (L_snap)", "`abaqus python extract_new_history.py`; `abaqus python extract_bracket_300K.py`; `python3 05_python_bridge/compute_stats.py`; `python3 05_python_bridge/analyze_bars_300K_dt0p5.py`; `python3 05_python_bridge/make_figs_final_b.py`", "*_curve.csv dos brackets, bar300K_L*nm_v10ms_dt0p5.dat"),
    ("Tabela 3.4 e fig04_lammps_vs_abaqus_bars.pdf (barras MD vs FE)", "`python3 05_python_bridge/analyze_bars_0K.py`; `python3 05_python_bridge/analyze_bars_300K.py`; `abaqus python extract_bar_odb.py ...`; `python3 05_python_bridge/make_figs_final_b.py`", "bar0K_L*nm_full.dat, bar300K_L*nm_v10ms_full.dat, abaqus_summary.csv, abaqus_summary_new.csv"),
    ("fig05_anharmonicity_and_rate.pdf (anarmonicidade, NLGEOM)", "`python3 05_python_bridge/compute_stats.py`; `python3 05_python_bridge/make_figs_final_c.py`", "bulk310_anharmonic_*.dat, bar0K_L*nm_xn_nlgeom_curve.csv"),
    ("Fig. 2.1 e Fig. 3.5 (geometria, SDEG, OVITO)", "`abaqus python extract_extra_abaqus.py`; `python3 05_python_bridge/fracture_diagnostics.py`; `python3 05_python_bridge/make_figs_final_a.py`", "sdeg_free_M3.json, 08_report/ovito_frames/*"),
    ("Tabela 4.1 e figura do GCI", "`python3 05_python_bridge/compute_gci.py`; `python3 05_python_bridge/make_figs_final_c.py`", "gci_*_r2_M*_curve.csv"),
    ("Tabela 4.2 (sementes, dt, seccao)", "`python3 05_python_bridge/analyze_md_verifications.py`; `python3 05_python_bridge/compute_stats.py`; `python3 05_python_bridge/analyze_bars_300K_dt0p5.py`", "bar300K_L5nm_*.dat, bar300K_L10nm_v10ms_dt0p5*.dat"),
    ("Deriva NVE (Sec. 2.2.2)", "`python3 05_python_bridge/check_nve_drift.py`", "nve_300K_dt1p0.dat, nve_300K_dt0p5.dat"),
    ("fig08_tabulated_law.pdf e linha da lei tabelada na Tabela 3.3", "`python3 05_python_bridge/make_tabulated_law.py`; `abaqus python make_300K_mean_and_tab.py`; `abaqus python make_retry_failed.py`; `abaqus python extract_bar_odb.py OUT:abaqus_summary_new.csv LIST:jobs_novos_todos.txt`; `python3 05_python_bridge/make_fig_tab_law.py`", "pull0K_Hmob11.dat, czm_tab_0K.json, bar0K_L*nm_tab*_curve.csv"),
    ("Verificacao de um elemento (Sec. 2.4)", "`abaqus python check_verif_odb.py` -> verif_summary.txt", "verif_coh_bilin.odb, verif_coh_xn.odb, verif_c3d8_ortho.odb"),
]

L = [
    "# Registo de Execucao (Execution Log) - Projeto C1 Cu Sigma5(310)[001]", "",
    "## 1. Maquinas e Software", "",
    "| Componente | Maquina A (LAMMPS + Python + OVITO) | Maquina B (Abaqus/Standard) |",
    "| :--- | :--- | :--- |",
    "| Sistema | MacBook Air (macOS 14.8.9, x86_64) | Desktop Windows 64-bit |",
    "| CPU / RAM | Intel Core i5 1.6 GHz / 8 GB | Intel Core i7-3667U 2.00 GHz / 8 GB |",
    f"| Software | LAMMPS ({lmp_ver}, `lmp_serial`); Python 3; OVITO | Abaqus/Standard 2023 (FlexNet IST) |", "",
    "## 2. Simulacoes LAMMPS (Maquina A)", "",
    "| Pasta | Log | Comando | Wallclock |", "| :--- | :--- | :--- | :---: |"
] + [f"| `{a}` | `{b}` | `{c}` | `{w}` |" for a, b, c, w in lmp_rows] + [
    "", "## 3. Simulacoes Abaqus/Standard 2023 (Maquina B)", "",
    f"### 3.1 Conjunto base e GCI (39 jobs — {base_src})", "",
    "| Job | Comando | Estado / Nota | CPU (s) | Wallclock (s) |", "| :--- | :--- | :--- | :---: | :---: |"
] + [f"| `{j}` | `{cmd}` | {st} | {c:.1f} | {w:.1f} |" for j, cmd, st, c, w in abq_base] + [
    "", "### 3.2 Verificacoes avancadas (`abaqus_timings_new.csv`, 14 jobs — tempos reais de `standard.exe` lidos do `.msg`)", "",
    "| Job | Comando | Estado / Nota | CPU (s) | Wallclock (s) |", "| :--- | :--- | :--- | :---: | :---: |"
] + [f"| `{j}` | `{cmd}` | {st} | {c:.1f} | {w:.1f} |" for j, cmd, st, c, w in abq_new] + [
    "", f"**Total Abaqus verificacoes ({len(abq_new)} jobs `.msg`):** CPU = {sum(c for _,_,_,c,_ in abq_new):.1f} s ({sum(c for _,_,_,c,_ in abq_new)/60:.2f} min) | Wallclock = {sum(w for _,_,_,_,w in abq_new):.1f} s ({sum(w for _,_,_,_,w in abq_new)/60:.2f} min).",
] + ([
    "", f"### 3.3 Jobs novos (`run_novas_abaqus.ps1` + `run_completar_abaqus.ps1`, {len(abq_ps)} jobs, {sum(1 for x in abq_ps if x[2] == 'COMPLETED')} COMPLETED — tempo de parede medido pelo PowerShell)", "",
    "| Job | Comando | Estado | CPU (s, .msg) | Wallclock (s) |", "| :--- | :--- | :--- | :---: | :---: |"
] + [f"| `{j}` | `{cmd}` | {st} | {c:.1f} | {w:.1f} |" for j, cmd, st, c, w in abq_ps] if abq_ps else []) + [
    "", "## 4. Scripts de Analise, Verificacao e Figuras (Python)", "",
    "| Script | Maquina | Comando | Wallclock (s) | Funcao / Saida |", "| :--- | :---: | :--- | :---: | :--- |"
] + [f"| `{s}` | {py_timed[s]['machine'] if s in py_timed else m} | "
     f"`{py_timed[s]['command'] if s in py_timed else ('abaqus python ' + s.split('/')[-1] if m == 'Maquina B' else 'python3 ' + s)}` | "
     f"{py_timed[s]['wallclock_s'] if s in py_timed else 'n/d'} | {d} |" for s, m, d in py_rows] + [
    "", "## 5. Mapa resultado -> comando", "",
    "| Resultado no relatorio | Comandos (por ordem) | Dados de entrada |", "| :--- | :--- | :--- |"
] + [f"| {r} | {c} | {d} |" for r, c, d in result_map] + [""]

(ROOT / "EXECUTION_LOG.md").write_text("\n".join(L))
print(f"OK: EXECUTION_LOG.md regenerado ({len(lmp_rows)} LAMMPS + {len(abq_base)} Abaqus base + {len(abq_new)} Abaqus .msg + {len(py_rows)} Python)")