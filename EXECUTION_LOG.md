# Registo de Execucao (Execution Log) - Projeto C1 Cu Sigma5(310)[001]

## 1. Maquinas e Software

| Componente | Maquina A (LAMMPS + Python + OVITO) | Maquina B (Abaqus/Standard) |
| :--- | :--- | :--- |
| Sistema | MacBook Air (macOS 14.8.9, x86_64) | Desktop Windows 64-bit |
| CPU / RAM | Intel Core i5 1.6 GHz / 8 GB | Intel Core i7-3667U 2.00 GHz / 8 GB |
| Software | LAMMPS (23 Jun 2022 - Update 1, `lmp_serial`); Python 3; OVITO | Abaqus/Standard 2023 (FlexNet IST) |

## 2. Simulacoes LAMMPS (Maquina A)

| Pasta | Log | Comando | Wallclock |
| :--- | :--- | :--- | :---: |
| `01_lammps_bulk` | `log.cu_anharmonic_310` | `lmp_serial -in in.cu_anharmonic_310 -log log.cu_anharmonic_310` | `0:00:00` |
| `01_lammps_bulk` | `log.cu_anharmonic_310_300K` | `lmp_serial -in in.cu_anharmonic_310_300K -log log.cu_anharmonic_310_300K` | `0:01:27` |
| `01_lammps_bulk` | `log.cu_bulk_0K` | `lmp_serial -in in.cu_bulk_0K -log log.cu_bulk_0K` | `0:00:01` |
| `01_lammps_bulk` | `log.cu_c44_300K` | `lmp_serial -in in.cu_c44_300K -log log.cu_c44_300K` | `0:33:35` |
| `01_lammps_bulk` | `log.cu_delta_check_0K` | `lmp_serial -in in.cu_delta_check_0K -log log.cu_delta_check_0K` | `0:00:01` |
| `01_lammps_bulk` | `log.cu_elastic_300K` | `lmp_serial -in in.cu_elastic_300K -log log.cu_elastic_300K` | `0:48:14` |
| `01_lammps_bulk` | `log.cu_npt_300K` | `lmp_serial -in in.cu_npt_300K -log log.cu_npt_300K` | `0:07:45` |
| `01_lammps_bulk` | `log.cu_nve_check` | `lmp_serial -in in.cu_nve_check -log log.cu_nve_check` | `0:05:19` |
| `02_lammps_gb_310` | `log.cu_gb_grid` | `lmp_serial -in in.cu_gb_grid -log log.cu_gb_grid` | `0:47:34` |
| `02_lammps_gb_310` | `log.cu_gb_verify` | `lmp_serial -in in.cu_gb_verify -log log.cu_gb_verify` | `0:00:30` |
| `02_lammps_gb_310` | `log.cu_surf_310` | `lmp_serial -in in.cu_surf_310 -log log.cu_surf_310` | `0:00:01` |
| `03_lammps_czm_pull` | `log.gb_eq_300K` | `lmp_serial -in in.cu_gb_eq_300K -log log.gb_eq_300K` | `0:01:37` |
| `03_lammps_czm_pull` | `log.gb_eq_300K_s2` | `lmp_serial -var seed 918273 -var stag s2 -in in.cu_gb_eq_300K_seed -log log.gb_eq_300K_s2` | `0:00:41` |
| `03_lammps_czm_pull` | `log.gb_eq_300K_s3` | `lmp_serial -var seed 135791 -var stag s3 -in in.cu_gb_eq_300K_seed -log log.gb_eq_300K_s3` | `0:00:43` |
| `03_lammps_czm_pull` | `log.gb_eq_300K_v2` | `lmp_serial -in in.cu_gb_eq_300K_v2 -log log.gb_eq_300K_v2` | `0:00:48` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob05` | `lmp_serial -var zmob 2.5 -var tag Hmob05 -in in.cu_pull_0K -log log.pull0K_Hmob05` | `0:01:28` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob08` | `lmp_serial -var zmob 4 -var tag Hmob08 -in in.cu_pull_0K -log log.pull0K_Hmob08` | `0:02:05` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob11` | `lmp_serial -var zmob 5.5 -var tag Hmob11 -in in.cu_pull_0K -log log.pull0K_Hmob11` | `0:02:53` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob11p6` | `lmp_serial -var zmob 5.8 -var tag Hmob11p6 -in in.cu_pull_0K -log log.pull0K_Hmob11p6` | `0:02:14` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob12p4` | `lmp_serial -var zmob 6.2 -var tag Hmob12p4 -in in.cu_pull_0K -log log.pull0K_Hmob12p4` | `0:02:17` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob13p2` | `lmp_serial -var zmob 6.6 -var tag Hmob13p2 -in in.cu_pull_0K -log log.pull0K_Hmob13p2` | `0:01:42` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob15` | `lmp_serial -var zmob 7.5 -var tag Hmob15 -in in.cu_pull_0K -log log.pull0K_Hmob15` | `0:04:12` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob25` | `lmp_serial -var zmob 12.5 -var tag Hmob25 -in in.cu_pull_0K -log log.pull0K_Hmob25` | `0:06:35` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms` | `lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var vtag v10ms -in in.cu_pull_300K -log log.pull300K_v10ms` | `0:05:54` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms_dt0p5` | `lmp_serial -var vel 0.10 -var nsteps 200000 -var ave_n 100 -var stag v2 -var vtag v10ms_dt0p5 -in in.cu_pull_300K_dt0p5 -log log.pull300K_v10ms_dt0p5` | `0:07:21` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms_dt0p5_s2` | `lmp_serial -var vel 0.10 -var nsteps 200000 -var ave_n 100 -var stag s2 -var vtag v10ms_dt0p5_s2 -in in.cu_pull_300K_dt0p5 -log log.pull300K_v10ms_dt0p5_s2` | `0:06:42` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms_dt0p5_s3` | `lmp_serial -var vel 0.10 -var nsteps 200000 -var ave_n 100 -var stag s3 -var vtag v10ms_dt0p5_s3 -in in.cu_pull_300K_dt0p5 -log log.pull300K_v10ms_dt0p5_s3` | `0:06:53` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms_s2` | `lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var stag s2 -var vtag v10ms_s2 -in in.cu_pull_300K_seed -log log.pull300K_v10ms_s2` | `0:03:41` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms_s3` | `lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var stag s3 -var vtag v10ms_s3 -in in.cu_pull_300K_seed -log log.pull300K_v10ms_s3` | `0:03:34` |
| `03_lammps_czm_pull` | `log.pull300K_v1ms` | `lmp_serial -var vel 0.01 -var nsteps 1000000 -var ave_n 500 -var vtag v1ms -in in.cu_pull_300K -log log.pull300K_v1ms` | `2:30:54` |
| `04_lammps_bars` | `log.bar0K_L10nm` | `lmp_serial -var Lnm 10 -var du 0.02 -var nsteps 750 -var dskip 75 -in in.bar_0K_pull -log log.bar0K_L10nm` | `0:22:54` |
| `04_lammps_bars` | `log.bar0K_L20nm` | `lmp_serial -var Lnm 20 -var du 0.04 -var nsteps 600 -var dskip 60 -in in.bar_0K_pull -log log.bar0K_L20nm` | `1:18:12` |
| `04_lammps_bars` | `log.bar0K_L20nm_cont` | `lmp_serial -var Lnm 20 -var u0 24.0 -var dE0 22.0653 -var du 0.05 -var nsteps 120 -var dskip 20 -in in.bar_0K_cont -log log.bar0K_L20nm_cont` | `0:22:42` |
| `04_lammps_bars` | `log.bar0K_L2nm` | `lmp_serial -var Lnm 2 -var du 0.02 -var nsteps 400 -var dskip 50 -in in.bar_0K_pull -log log.bar0K_L2nm` | `0:03:01` |
| `04_lammps_bars` | `log.bar0K_L40nm` | `lmp_serial -var Lnm 40 -var du 0.05 -var nsteps 840 -var dskip 84 -in in.bar_0K_pull -log log.bar0K_L40nm` | `5:25:05` |
| `04_lammps_bars` | `log.bar0K_L40nm_cont` | `lmp_serial -var Lnm 40 -var u0 42.0 -var dE0 34.9780 -var du 0.10 -var nsteps 150 -var dskip 25 -in in.bar_0K_cont -log log.bar0K_L40nm_cont` | `11:37:02` |
| `04_lammps_bars` | `log.bar0K_L5nm` | `lmp_serial -var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull -log log.bar0K_L5nm` | `0:12:52` |
| `04_lammps_bars` | `log.bar0K_L5nm_2x2` | `lmp_serial -var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull_2x2 -log log.bar0K_L5nm_2x2` | `0:26:25` |
| `04_lammps_bars` | `log.bar0K_relax_L3nm` | `lmp_serial -var Lnm 3 -in in.bar_0K_relax -log log.bar0K_relax_L3nm` | `0:00:01` |
| `04_lammps_bars` | `log.bar0K_relax_L4nm` | `lmp_serial -var Lnm 4 -in in.bar_0K_relax -log log.bar0K_relax_L4nm` | `0:00:01` |
| `04_lammps_bars` | `log.bar300K_L10nm_v10ms` | `lmp_serial -var Lnm 10 -var vel 0.10 -var nsteps 180000 -var ave_n 50 -var seed 492845 -var tag L10nm_v10ms -in in.bar_300K_pull -log log.bar300K_L10nm_v10ms` | `0:12:04` |
| `04_lammps_bars` | `log.bar300K_L10nm_v10ms_dt0p5` | `lmp_serial -var Lnm 10 -var vel 0.10 -var nsteps 360000 -var ave_n 100 -var seed 492845 -var tag L10nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L10nm_v10ms_dt0p5` | `0:23:32` |
| `04_lammps_bars` | `log.bar300K_L10nm_v10ms_dt0p5_s2` | `lmp_serial -var Lnm 10 -var vel 0.10 -var nsteps 360000 -var ave_n 100 -var seed 918273 -var tag L10nm_v10ms_dt0p5_s2 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L10nm_v10ms_dt0p5_s2` | `0:23:17` |
| `04_lammps_bars` | `log.bar300K_L10nm_v10ms_dt0p5_s3` | `lmp_serial -var Lnm 10 -var vel 0.10 -var nsteps 360000 -var ave_n 100 -var seed 135791 -var tag L10nm_v10ms_dt0p5_s3 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L10nm_v10ms_dt0p5_s3` | `0:23:47` |
| `04_lammps_bars` | `log.bar300K_L20nm_cont` | `lmp_serial -var Lnm 20 -var nsteps 105000 -var ave_n 100 -in in.bar_300K_cont -log log.bar300K_L20nm_cont` | `0:14:09` |
| `04_lammps_bars` | `log.bar300K_L20nm_v10ms` | `lmp_serial -var Lnm 20 -var vel 0.10 -var nsteps 280000 -var ave_n 100 -var seed 492845 -var tag L20nm_v10ms -in in.bar_300K_pull -log log.bar300K_L20nm_v10ms` | `0:35:19` |
| `04_lammps_bars` | `log.bar300K_L2nm_v10ms` | `lmp_serial -var Lnm 2 -var vel 0.10 -var nsteps 80000 -var ave_n 50 -var seed 492845 -var tag L2nm_v10ms -in in.bar_300K_pull -log log.bar300K_L2nm_v10ms` | `0:02:34` |
| `04_lammps_bars` | `log.bar300K_L2nm_v10ms_dt0p5` | `lmp_serial -var Lnm 2 -var vel 0.10 -var nsteps 160000 -var ave_n 100 -var seed 492845 -var tag L2nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L2nm_v10ms_dt0p5` | `0:04:17` |
| `04_lammps_bars` | `log.bar300K_L3nm_v10ms_dt0p5` | `lmp_serial -var Lnm 3 -var vel 0.10 -var nsteps 180000 -var ave_n 100 -var seed 492845 -var tag L3nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L3nm_v10ms_dt0p5` | `0:06:00` |
| `04_lammps_bars` | `log.bar300K_L40nm_cont` | `lmp_serial -var Lnm 40 -var nsteps 150000 -var ave_n 150 -in in.bar_300K_cont -log log.bar300K_L40nm_cont` | `0:32:42` |
| `04_lammps_bars` | `log.bar300K_L40nm_v10ms` | `lmp_serial -var Lnm 40 -var vel 0.10 -var nsteps 480000 -var ave_n 150 -var seed 492845 -var tag L40nm_v10ms -in in.bar_300K_pull -log log.bar300K_L40nm_v10ms` | `2:27:13` |
| `04_lammps_bars` | `log.bar300K_L4nm_v10ms_dt0p5` | `lmp_serial -var Lnm 4 -var vel 0.10 -var nsteps 200000 -var ave_n 100 -var seed 492845 -var tag L4nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L4nm_v10ms_dt0p5` | `0:08:39` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms` | `0:05:23` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_2x2` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_2x2 -in in.bar_300K_pull_2x2 -log log.bar300K_L5nm_v10ms_2x2` | `0:23:26` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_4x4` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_4x4 -in in.bar_300K_pull_4x4 -log log.bar300K_L5nm_v10ms_4x4` | `1:19:49` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p25` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 420000 -var ave_n 200 -var seed 492845 -var tag L5nm_v10ms_dt0p25 -in in.bar_300K_pull_dt0p25 -log log.bar300K_L5nm_v10ms_dt0p25` | `0:24:44` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p25_s2` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 420000 -var ave_n 200 -var seed 918273 -var tag L5nm_v10ms_dt0p25_s2 -in in.bar_300K_pull_dt0p25 -log log.bar300K_L5nm_v10ms_dt0p25_s2` | `0:18:51` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p25_s3` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 420000 -var ave_n 200 -var seed 135791 -var tag L5nm_v10ms_dt0p25_s3 -in in.bar_300K_pull_dt0p25 -log log.bar300K_L5nm_v10ms_dt0p25_s3` | `0:18:57` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p5` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 492845 -var tag L5nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L5nm_v10ms_dt0p5` | `0:16:09` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p5_s2` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 918273 -var tag L5nm_v10ms_dt0p5_s2 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L5nm_v10ms_dt0p5_s2` | `0:10:47` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p5_s3` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 135791 -var tag L5nm_v10ms_dt0p5_s3 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L5nm_v10ms_dt0p5_s3` | `0:10:37` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s2` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 918273 -var tag L5nm_v10ms_s2 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s2` | `0:06:12` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s3` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 135791 -var tag L5nm_v10ms_s3 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s3` | `0:20:39` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s4` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 246802 -var tag L5nm_v10ms_s4 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s4` | `0:18:29` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s5` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 774411 -var tag L5nm_v10ms_s5 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s5` | `0:05:30` |
| `04_lammps_bars` | `log.bar300K_L5nm_v1ms` | `lmp_serial -var Lnm 5 -var vel 0.01 -var nsteps 1200000 -var ave_n 500 -var seed 492845 -var tag L5nm_v1ms -in in.bar_300K_pull -log log.bar300K_L5nm_v1ms` | `0:45:01` |

## 3. Simulacoes Abaqus/Standard 2023 (Maquina B)

### 3.1 Conjunto base e GCI (39 jobs — tempos reais de `standard.exe` (.msg) em 3 de 39 jobs)

| Job | Comando | Estado / Nota | CPU (s) | Wallclock (s) |
| :--- | :--- | :--- | :---: | :---: |
| `bar0K_L10nm_bilin` | `abaqus job=bar0K_L10nm_bilin input=bar0K_L10nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.5 | 0.0 |
| `bar0K_L10nm_xn` | `abaqus job=bar0K_L10nm_xn input=bar0K_L10nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar0K_L1nm_bilin` | `abaqus job=bar0K_L1nm_bilin input=bar0K_L1nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar0K_L1nm_xn` | `abaqus job=bar0K_L1nm_xn input=bar0K_L1nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar0K_L20nm_bilin` | `abaqus job=bar0K_L20nm_bilin input=bar0K_L20nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.5 | 1.0 |
| `bar0K_L20nm_xn` | `abaqus job=bar0K_L20nm_xn input=bar0K_L20nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar0K_L2nm_bilin` | `abaqus job=bar0K_L2nm_bilin input=bar0K_L2nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar0K_L2nm_xn` | `abaqus job=bar0K_L2nm_xn input=bar0K_L2nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar0K_L3nm_bilin` | `abaqus job=bar0K_L3nm_bilin input=bar0K_L3nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar0K_L3nm_xn` | `abaqus job=bar0K_L3nm_xn input=bar0K_L3nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar0K_L40nm_bilin` | `abaqus job=bar0K_L40nm_bilin input=bar0K_L40nm_bilin.inp interactive ask_delete=OFF` | INCOMPLETE (nao convergiu no pico) | 0.7 | 0.0 |
| `bar0K_L40nm_xn` | `abaqus job=bar0K_L40nm_xn input=bar0K_L40nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.6 | 0.0 |
| `bar0K_L5nm_bilin` | `abaqus job=bar0K_L5nm_bilin input=bar0K_L5nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar0K_L5nm_xn` | `abaqus job=bar0K_L5nm_xn input=bar0K_L5nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar300K1ms_L5nm_bilin` | `abaqus job=bar300K1ms_L5nm_bilin input=bar300K1ms_L5nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar300K1ms_L5nm_xn` | `abaqus job=bar300K1ms_L5nm_xn input=bar300K1ms_L5nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L10nm_xn` | `abaqus job=bar300K_L10nm_xn input=bar300K_L10nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L20nm_xn` | `abaqus job=bar300K_L20nm_xn input=bar300K_L20nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.6 | 1.0 |
| `bar300K_L2nm_bilin` | `abaqus job=bar300K_L2nm_bilin input=bar300K_L2nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar300K_L2nm_xn` | `abaqus job=bar300K_L2nm_xn input=bar300K_L2nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L3nm_bilin` | `abaqus job=bar300K_L3nm_bilin input=bar300K_L3nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar300K_L3nm_xn` | `abaqus job=bar300K_L3nm_xn input=bar300K_L3nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L40nm_xn` | `abaqus job=bar300K_L40nm_xn input=bar300K_L40nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.6 | 1.0 |
| `bar300K_L5nm_bilin` | `abaqus job=bar300K_L5nm_bilin input=bar300K_L5nm_bilin.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L5nm_xn` | `abaqus job=bar300K_L5nm_xn input=bar300K_L5nm_xn.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `gci_free_M1` | `abaqus job=gci_free_M1 input=gci_free_M1.inp interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.3 | 1.0 |
| `gci_free_M2` | `abaqus job=gci_free_M2 input=gci_free_M2.inp interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.4 | 1.0 |
| `gci_free_M3` | `abaqus job=gci_free_M3 input=gci_free_M3.inp interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.4 | 0.0 |
| `gci_free_r2_M1` | `abaqus job=gci_free_r2_M1 input=gci_free_r2_M1.inp interactive ask_delete=OFF` | COMPLETED (GCI usa pico; pos-pico fora de G_dmd) | 0.3 | 1.0 |
| `gci_free_r2_M2` | `abaqus job=gci_free_r2_M2 input=gci_free_r2_M2.inp interactive ask_delete=OFF` | COMPLETED (GCI usa pico; pos-pico fora de G_dmd) | 0.3 | 0.0 |
| `gci_free_r2_M3` | `abaqus job=gci_free_r2_M3 input=gci_free_r2_M3.inp interactive ask_delete=OFF` | COMPLETED | 0.5 | 0.0 |
| `gci_pbc_M1` | `abaqus job=gci_pbc_M1 input=gci_pbc_M1.inp interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.4 | 0.0 |
| `gci_pbc_M3` | `abaqus job=gci_pbc_M3 input=gci_pbc_M3.inp interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.6 | 1.0 |
| `gci_pbc_r2_M1` | `abaqus job=gci_pbc_r2_M1 input=gci_pbc_r2_M1.inp interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `gci_pbc_r2_M2` | `abaqus job=gci_pbc_r2_M2 input=gci_pbc_r2_M2.inp interactive ask_delete=OFF` | COMPLETED | 0.6 | 0.0 |
| `gci_pbc_r2_M3` | `abaqus job=gci_pbc_r2_M3 input=gci_pbc_r2_M3.inp interactive ask_delete=OFF` | COMPLETED | 0.8 | 1.0 |
| `verif_c3d8_ortho` | `abaqus job=verif_c3d8_ortho input=verif_c3d8_ortho.inp interactive ask_delete=OFF` | COMPLETED | 0.1 | 0.0 |
| `verif_coh_bilin` | `abaqus job=verif_coh_bilin input=verif_coh_bilin.inp interactive ask_delete=OFF` | COMPLETED | 4.1 | 6.0 |
| `verif_coh_xn` | `abaqus job=verif_coh_xn input=verif_coh_xn.inp interactive ask_delete=OFF` | COMPLETED | 4.2 | 5.0 |

### 3.2 Verificacoes avancadas (`abaqus_timings_new.csv`, 14 jobs — tempos reais de `standard.exe` lidos do `.msg`)

| Job | Comando | Estado / Nota | CPU (s) | Wallclock (s) |
| :--- | :--- | :--- | :---: | :---: |
| `bar0K_L1p4nm_xn` | `abaqus job=bar0K_L1p4nm_xn input=bar0K_L1p4nm_xn.inp interactive ask_delete=OFF` | COMPLETED (0 K tight L_snap bracket, .msg) | 20.0 | 22.0 |
| `bar0K_L1p5nm_xn` | `abaqus job=bar0K_L1p5nm_xn input=bar0K_L1p5nm_xn.inp interactive ask_delete=OFF` | COMPLETED (0 K tight L_snap bracket, .msg) | 25.0 | 26.0 |
| `bar0K_L1p6nm_xn` | `abaqus job=bar0K_L1p6nm_xn input=bar0K_L1p6nm_xn.inp interactive ask_delete=OFF` | COMPLETED (0 K tight L_snap bracket, .msg) | 24.0 | 26.0 |
| `bar0K_L20nm_xn_nlgeom` | `abaqus job=bar0K_L20nm_xn_nlgeom input=bar0K_L20nm_xn_nlgeom.inp interactive ask_delete=OFF` | COMPLETED (NLGEOM=YES sensitivity, .msg) | 118.0 | 126.0 |
| `bar0K_L2p6nm_bilin` | `abaqus job=bar0K_L2p6nm_bilin input=bar0K_L2p6nm_bilin.inp interactive ask_delete=OFF` | COMPLETED (0 K tight L_snap bracket, .msg) | 30.0 | 31.0 |
| `bar0K_L2p7nm_bilin` | `abaqus job=bar0K_L2p7nm_bilin input=bar0K_L2p7nm_bilin.inp interactive ask_delete=OFF` | COMPLETED (0 K tight L_snap bracket, .msg) | 29.0 | 31.0 |
| `bar0K_L2p8nm_bilin` | `abaqus job=bar0K_L2p8nm_bilin input=bar0K_L2p8nm_bilin.inp interactive ask_delete=OFF` | COMPLETED (0 K tight L_snap bracket, .msg) | 29.0 | 31.0 |
| `bar0K_L5nm_xn_nlgeom` | `abaqus job=bar0K_L5nm_xn_nlgeom input=bar0K_L5nm_xn_nlgeom.inp interactive ask_delete=OFF` | COMPLETED (NLGEOM=YES sensitivity, .msg) | 68.0 | 70.0 |
| `bar300K_L2p1nm_xn` | `abaqus job=bar300K_L2p1nm_xn input=bar300K_L2p1nm_xn.inp interactive ask_delete=OFF` | COMPLETED (300 K tight L_snap bracket, .msg) | 35.0 | 43.0 |
| `bar300K_L2p2nm_xn` | `abaqus job=bar300K_L2p2nm_xn input=bar300K_L2p2nm_xn.inp interactive ask_delete=OFF` | COMPLETED (300 K tight L_snap bracket, .msg) | 50.0 | 54.0 |
| `bar300K_L2p3nm_xn` | `abaqus job=bar300K_L2p3nm_xn input=bar300K_L2p3nm_xn.inp interactive ask_delete=OFF` | COMPLETED (300 K tight L_snap bracket, .msg) | 48.0 | 62.0 |
| `bar300K_L3p7nm_bilin` | `abaqus job=bar300K_L3p7nm_bilin input=bar300K_L3p7nm_bilin.inp interactive ask_delete=OFF` | COMPLETED (300 K tight L_snap bracket, .msg) | 44.0 | 48.0 |
| `bar300K_L3p8nm_bilin` | `abaqus job=bar300K_L3p8nm_bilin input=bar300K_L3p8nm_bilin.inp interactive ask_delete=OFF` | COMPLETED (300 K tight L_snap bracket, .msg) | 35.0 | 37.0 |
| `bar300K_L3p9nm_bilin` | `abaqus job=bar300K_L3p9nm_bilin input=bar300K_L3p9nm_bilin.inp interactive ask_delete=OFF` | COMPLETED (300 K tight L_snap bracket, .msg) | 38.0 | 39.0 |

**Total Abaqus verificacoes (14 jobs `.msg`):** CPU = 593.0 s (9.88 min) | Wallclock = 646.0 s (10.77 min).

### 3.3 Jobs novos (`run_novas_abaqus.ps1` + `run_completar_abaqus.ps1`, 31 jobs, 28 COMPLETED — tempo de parede medido pelo PowerShell)

| Job | Comando | Estado | CPU (s, .msg) | Wallclock (s) |
| :--- | :--- | :--- | :---: | :---: |
| `bar300Kmean_L2nm_xn` | `abaqus job=bar300Kmean_L2nm_xn interactive ask_delete=OFF` | COMPLETED | 23.0 | 44.8 |
| `bar300Kmean_L3nm_xn` | `abaqus job=bar300Kmean_L3nm_xn interactive ask_delete=OFF` | COMPLETED | 30.0 | 42.7 |
| `bar300Kmean_L5nm_xn` | `abaqus job=bar300Kmean_L5nm_xn interactive ask_delete=OFF` | COMPLETED | 40.0 | 54.8 |
| `bar300Kmean_L10nm_xn` | `abaqus job=bar300Kmean_L10nm_xn interactive ask_delete=OFF` | COMPLETED | 48.0 | 61.0 |
| `bar300Kmean_L20nm_xn` | `abaqus job=bar300Kmean_L20nm_xn interactive ask_delete=OFF` | INCOMPLETE | 24.0 | 40.7 |
| `bar300Kmean_L40nm_xn` | `abaqus job=bar300Kmean_L40nm_xn interactive ask_delete=OFF` | COMPLETED | 120.0 | 133.4 |
| `bar300Kmean_L2nm_bilin` | `abaqus job=bar300Kmean_L2nm_bilin interactive ask_delete=OFF` | COMPLETED | 21.0 | 34.7 |
| `bar300Kmean_L3nm_bilin` | `abaqus job=bar300Kmean_L3nm_bilin interactive ask_delete=OFF` | COMPLETED | 28.0 | 42.6 |
| `bar300Kmean_L5nm_bilin` | `abaqus job=bar300Kmean_L5nm_bilin interactive ask_delete=OFF` | COMPLETED | 37.0 | 50.5 |
| `bar300Kmean_L10nm_bilin` | `abaqus job=bar300Kmean_L10nm_bilin interactive ask_delete=OFF` | COMPLETED | 45.0 | 58.8 |
| `bar300Kmean_L20nm_bilin` | `abaqus job=bar300Kmean_L20nm_bilin interactive ask_delete=OFF` | COMPLETED | 64.0 | 77.0 |
| `bar300Kmean_L2p1nm_xn` | `abaqus job=bar300Kmean_L2p1nm_xn interactive ask_delete=OFF` | COMPLETED | 27.0 | 40.5 |
| `bar300Kmean_L2p2nm_xn` | `abaqus job=bar300Kmean_L2p2nm_xn interactive ask_delete=OFF` | COMPLETED | 31.0 | 45.2 |
| `bar300Kmean_L2p3nm_xn` | `abaqus job=bar300Kmean_L2p3nm_xn interactive ask_delete=OFF` | COMPLETED | 31.0 | 44.8 |
| `bar300Kmean_L3p7nm_bilin` | `abaqus job=bar300Kmean_L3p7nm_bilin interactive ask_delete=OFF` | COMPLETED | 33.0 | 46.8 |
| `bar300Kmean_L3p8nm_bilin` | `abaqus job=bar300Kmean_L3p8nm_bilin interactive ask_delete=OFF` | COMPLETED | 33.0 | 46.6 |
| `bar300Kmean_L3p9nm_bilin` | `abaqus job=bar300Kmean_L3p9nm_bilin interactive ask_delete=OFF` | COMPLETED | 36.0 | 48.7 |
| `bar0K_L2nm_tab` | `abaqus job=bar0K_L2nm_tab interactive ask_delete=OFF` | COMPLETED | 24.0 | 36.6 |
| `bar0K_L5nm_tab` | `abaqus job=bar0K_L5nm_tab interactive ask_delete=OFF` | COMPLETED | 45.0 | 56.9 |
| `bar0K_L10nm_tab` | `abaqus job=bar0K_L10nm_tab interactive ask_delete=OFF` | COMPLETED | 49.0 | 64.2 |
| `bar0K_L20nm_tab` | `abaqus job=bar0K_L20nm_tab interactive ask_delete=OFF` | COMPLETED | 77.0 | 90.9 |
| `bar0K_L40nm_tab` | `abaqus job=bar0K_L40nm_tab interactive ask_delete=OFF` | INCOMPLETE | 73.0 | 91.0 |
| `bar0K_L1nm_tab` | `abaqus job=bar0K_L1nm_tab interactive ask_delete=OFF` | COMPLETED | 19.0 | 32.4 |
| `bar0K_L1p1nm_tab` | `abaqus job=bar0K_L1p1nm_tab interactive ask_delete=OFF` | COMPLETED | 18.0 | 32.3 |
| `bar0K_L1p2nm_tab` | `abaqus job=bar0K_L1p2nm_tab interactive ask_delete=OFF` | COMPLETED | 18.0 | 32.6 |
| `bar300Kmean_L20nm_xn_r2` | `abaqus job=bar300Kmean_L20nm_xn_r2 interactive ask_delete=OFF` | COMPLETED | 153.0 | 169.4 |
| `bar0K_L40nm_tab_r2` | `abaqus job=bar0K_L40nm_tab_r2 interactive ask_delete=OFF` | INCOMPLETE | 88.0 | 107.2 |
| `verif_c3d8_ortho` | `abaqus job=verif_c3d8_ortho interactive ask_delete=OFF` | COMPLETED | 0.1 | 13.1 |
| `verif_coh_bilin` | `abaqus job=verif_coh_bilin interactive ask_delete=OFF` | COMPLETED | 4.1 | 18.4 |
| `verif_coh_xn` | `abaqus job=verif_coh_xn interactive ask_delete=OFF` | COMPLETED | 4.2 | 18.3 |
| `bar0K_L10nm_tab_r2` | `abaqus job=bar0K_L10nm_tab_r2 interactive ask_delete=OFF` | COMPLETED | 124.0 | 139.6 |

## 4. Scripts de Analise, Verificacao e Figuras (Python)

| Script | Maquina | Comando | Wallclock (s) | Funcao / Saida |
| :--- | :---: | :--- | :---: | :--- |
| `05_python_bridge/analyze_elastic_300K.py` | Maquina A | `python3 05_python_bridge/analyze_elastic_300K.py` | n/d | Cij a 300 K com erro padrao por blocos -> cu_elastic_summary.json |
| `05_python_bridge/analyze_npt_300K.py` | Maquina A | `python3 05_python_bridge/analyze_npt_300K.py` | n/d | Parametro de rede a(300 K) do NPT |
| `05_python_bridge/analyze_gb_grid.py` | Maquina A | `python3 05_python_bridge/analyze_gb_grid.py` | n/d | Minimo de gamma_GB na grelha 10x10 x 4 cortes |
| `05_python_bridge/check_nve_drift.py` | Maquina A | `python3 05_python_bridge/check_nve_drift.py` | n/d | Deriva de energia NVE a dt = 1.0 e 0.5 fs |
| `05_python_bridge/analyze_czm_0K.py` | Maquina A | `python3 05_python_bridge/analyze_czm_0K.py` | n/d | Lei coesiva 0 K (varrimento de L_mob) -> czm_0K_params.json |
| `05_python_bridge/analyze_bars_0K.py` | Maquina A | `python3 05_python_bridge/analyze_bars_0K.py` | n/d | Barras 0 K (pico, snap-back, energia) -> bars_0K_summary.json |
| `05_python_bridge/analyze_bars_300K.py` | Maquina A | `python3 05_python_bridge/analyze_bars_300K.py` | n/d | Barras 300 K -> bars_300K_summary.json |
| `05_python_bridge/analyze_md_verifications.py` | Maquina A | `python3 05_python_bridge/analyze_md_verifications.py` | n/d | 5 sementes, seccoes 2x2/4x4 -> md_verifications_summary.json |
| `05_python_bridge/compute_gci.py` | Maquina A | `python3 05_python_bridge/compute_gci.py` | n/d | GCI de Roache (r = 2) -> gci_r2_summary.json |
| `05_python_bridge/analyze_czm_300K.py` | Maquina A | `python3 05_python_bridge/analyze_czm_300K.py` | n/d | Calibracao CZM 300 K (1 e 10 m/s) -> czm_300K_params.json |
| `05_python_bridge/fracture_diagnostics.py` | Maquina A | `python3 05_python_bridge/fracture_diagnostics.py` | n/d | Contagem atomos transferidos, gaps 3D finais e exportacao OVITO -> fracture_diagnostics_summary.json |
| `05_python_bridge/compute_stats.py` | Maquina A | `python3 05_python_bridge/compute_stats.py` | n/d | Estatisticas centralizadas (bulk [310], 3 sementes CZM/dt, pooled dt<=0.5 fs, area, fillet L_snap) -> all_computed_stats.json |
| `05_python_bridge/make_figs_final_a.py` | Maquina A | `python3 05_python_bridge/make_figs_final_a.py` | n/d | Gera fig01_system_and_sdeg.pdf e fig06_ovito_mechanisms.pdf |
| `05_python_bridge/make_figs_final_b.py` | Maquina A | `python3 05_python_bridge/make_figs_final_b.py` | n/d | Gera fig02_czm_laws.pdf, fig03_abaqus_snapback.pdf e fig04_lammps_vs_abaqus_bars.pdf |
| `05_python_bridge/make_figs_final_c.py` | Maquina A | `python3 05_python_bridge/make_figs_final_c.py` | n/d | Gera fig05_anharmonicity_and_rate.pdf e fig07_gci_mesh_convergence.pdf |
| `06_abaqus_bars/make_extra_abaqus.py` | Maquina B | `abaqus python make_extra_abaqus.py` | n/d | Gera .inp de NLGEOM=YES (L=5,20 nm) e brackets 0 K (1.4-1.6 XN; 2.6-2.8 Bilin) |
| `06_abaqus_bars/make_bracket_300K.py` | Maquina B | `abaqus python make_bracket_300K.py` | n/d | Gera .inp de brackets 300 K (2.1-2.3 XN; 3.7-3.9 Bilin) |
| `06_abaqus_bars/extract_new_history.py` | Maquina B | `abaqus python extract_new_history.py` | n/d | Extrai curvas Riks completas (RP U3 + LPF) para os 8 jobs 0 K/NLGEOM |
| `06_abaqus_bars/extract_bracket_300K.py` | Maquina B | `abaqus python extract_bracket_300K.py` | n/d | Extrai curvas Riks completas (RP U3 + LPF) para os 6 jobs bracket 300 K |
| `06_abaqus_bars/extract_extra_abaqus.py` | Maquina B | `abaqus python extract_extra_abaqus.py` | n/d | Exporta contorno SDEG da malha M3 livre -> sdeg_free_M3.json |
| `06_abaqus_bars/extract_timings.py` | Maquina B | `abaqus python extract_timings.py` | n/d | Extrai JOB TIME SUMMARY (.msg, notacao cientifica) -> abaqus_timings_new.csv |
| `05_python_bridge/make_execution_log.py` | Maquina A | `python3 05_python_bridge/make_execution_log.py` | n/d | Regenera este ficheiro EXECUTION_LOG.md a partir dos logs reais |
| `05_python_bridge/analyze_czm_300K_seeds.py` | Maquina A | `python3 05_python_bridge/analyze_czm_300K_seeds.py` | 9.3 | Lei 300 K por semente, dt = 1.0 vs 0.5 fs, calibracao media para o FE -> czm_300K_seeds_summary.json |
| `05_python_bridge/analyze_bars_300K_dt0p5.py` | Maquina A | `python3 05_python_bridge/analyze_bars_300K_dt0p5.py` | 0.6 | Barras 300 K a dt = 0.5 fs: 3 sementes em L = 10 nm e intervalo de snap-back L = 2-5 nm -> bars_300K_dt0p5_summary.json |
| `05_python_bridge/make_fig_tab_law.py` | Maquina A | `python3 05_python_bridge/make_fig_tab_law.py` | n/d | Gera fig07_tabulated_law.pdf (lei tabelada: leis, Riks em torno de L_snap, barras a 0 K) |
| `05_python_bridge/make_tabulated_law.py` | Maquina A | `python3 05_python_bridge/make_tabulated_law.py` | 0.3 | Lei coesiva tabelada a partir da curva MD a 0 K -> 06_abaqus_bars/czm_tab_0K.json |
| `05_python_bridge/run_python_timed.py` | Maquina A | `python3 05_python_bridge/run_python_timed.py` | n/d | Corre scripts e regista tempo e maquina -> python_timings.csv |
| `06_abaqus_bars/make_300K_mean_and_tab.py` | Maquina B | `abaqus python make_300K_mean_and_tab.py` | n/d | Gera .inp 300 K (media de 3 sementes) e 0 K (lei tabelada) -> jobs_300K_mean_and_tab.txt |

## 5. Mapa resultado -> comando

| Resultado no relatorio | Comandos (por ordem) | Dados de entrada |
| :--- | :--- | :--- |
| Tabela 3.1 (Cij, a, gamma_s, gamma_GB) | `python3 05_python_bridge/analyze_elastic_300K.py`; `python3 05_python_bridge/analyze_gb_grid.py` | log.cu_bulk_0K, log.cu_elastic_300K, log.cu_c44_300K, log.cu_npt_300K, gb310_grid_400.csv, surf310_summary.csv |
| Tabela 3.2 e fig02_czm_laws.pdf (leis coesivas) | `python3 05_python_bridge/analyze_czm_0K.py`; `python3 05_python_bridge/analyze_czm_300K.py`; `python3 05_python_bridge/analyze_czm_300K_seeds.py`; `python3 05_python_bridge/make_figs_final_b.py` | pull0K_Hmob*.dat, pull300K_*.dat |
| Tabela 3.3 e fig03_abaqus_snapback.pdf (L_snap) | `abaqus python extract_new_history.py`; `abaqus python extract_bracket_300K.py`; `python3 05_python_bridge/compute_stats.py`; `python3 05_python_bridge/analyze_bars_300K_dt0p5.py`; `python3 05_python_bridge/make_figs_final_b.py` | *_curve.csv dos brackets, bar300K_L*nm_v10ms_dt0p5.dat |
| Tabela 3.4 e fig04_lammps_vs_abaqus_bars.pdf (barras MD vs FE) | `python3 05_python_bridge/analyze_bars_0K.py`; `python3 05_python_bridge/analyze_bars_300K.py`; `abaqus python extract_bar_odb.py ...`; `python3 05_python_bridge/make_figs_final_b.py` | bar0K_L*nm_full.dat, bar300K_L*nm_v10ms_full.dat, abaqus_summary.csv, abaqus_summary_new.csv |
| fig05_anharmonicity_and_rate.pdf (anarmonicidade, NLGEOM) | `python3 05_python_bridge/compute_stats.py`; `python3 05_python_bridge/make_figs_final_c.py` | bulk310_anharmonic_*.dat, bar0K_L*nm_xn_nlgeom_curve.csv |
| Fig. 2.1 e Fig. 3.5 (geometria, SDEG, OVITO) | `abaqus python extract_extra_abaqus.py`; `python3 05_python_bridge/fracture_diagnostics.py`; `python3 05_python_bridge/make_figs_final_a.py` | sdeg_free_M3.json, 08_report/ovito_frames/* |
| Tabela 4.1 e figura do GCI | `python3 05_python_bridge/compute_gci.py`; `python3 05_python_bridge/make_figs_final_c.py` | gci_*_r2_M*_curve.csv |
| Tabela 4.2 (sementes, dt, seccao) | `python3 05_python_bridge/analyze_md_verifications.py`; `python3 05_python_bridge/compute_stats.py`; `python3 05_python_bridge/analyze_bars_300K_dt0p5.py` | bar300K_L5nm_*.dat, bar300K_L10nm_v10ms_dt0p5*.dat |
| Deriva NVE (Sec. 2.2.2) | `python3 05_python_bridge/check_nve_drift.py` | nve_300K_dt1p0.dat, nve_300K_dt0p5.dat |
| fig07_tabulated_law.pdf e linha da lei tabelada na Tabela 3.3 | `python3 05_python_bridge/make_tabulated_law.py`; `abaqus python make_300K_mean_and_tab.py`; `abaqus python make_retry_failed.py`; `abaqus python extract_bar_odb.py OUT:abaqus_summary_new.csv LIST:jobs_novos_todos.txt`; `python3 05_python_bridge/make_fig_tab_law.py` | pull0K_Hmob11.dat, czm_tab_0K.json, bar0K_L*nm_tab*_curve.csv |
| Verificacao de um elemento (Sec. 2.4) | `abaqus python check_verif_odb.py` -> verif_summary.txt | verif_coh_bilin.odb, verif_coh_xn.odb, verif_c3d8_ortho.odb |
