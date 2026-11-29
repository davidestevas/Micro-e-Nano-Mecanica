# Registo de Execucao (Execution Log) - Projeto C1 Cu Sigma5(310)[001]

## 1. Maquinas e Software

| Componente | Maquina A (LAMMPS + Python) | Maquina B (Abaqus/Standard) |
| :--- | :--- | :--- |
| Sistema | MacBook Air (macOS 14.8.9, x86_64) | Desktop Windows 64-bit |
| CPU / RAM | Intel Core i5 1.6 GHz / 8 GB | Intel Core i7-3667U 2.00 GHz / 8 GB |
| Software | LAMMPS (23 Jun 2022 - Update 1, `lmp_serial`); Python 3 | Abaqus/Standard 2023 (FlexNet IST) |

## 2. Simulacoes LAMMPS (Maquina A)

| Pasta | Log | Comando | Wallclock |
| :--- | :--- | :--- | :---: |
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
| `03_lammps_czm_pull` | `log.gb_eq_300K_v2` | `lmp_serial -in in.cu_gb_eq_300K_v2 -log log.gb_eq_300K_v2` | `0:00:48` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob05` | `lmp_serial -var Hmob 5 -in in.cu_pull_0K -log log.pull0K_Hmob05` | `0:01:28` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob08` | `lmp_serial -var Hmob 8 -in in.cu_pull_0K -log log.pull0K_Hmob08` | `0:02:05` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob11` | `lmp_serial -var Hmob 11 -in in.cu_pull_0K -log log.pull0K_Hmob11` | `0:02:53` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob15` | `lmp_serial -var Hmob 15 -in in.cu_pull_0K -log log.pull0K_Hmob15` | `0:04:12` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob25` | `lmp_serial -var Hmob 25 -in in.cu_pull_0K -log log.pull0K_Hmob25` | `0:06:35` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms` | `lmp_serial -var vel 0.10 -var nsteps 100000 -var ave_n 50 -var tag v10ms -in in.cu_pull_300K -log log.pull300K_v10ms` | `0:05:54` |
| `03_lammps_czm_pull` | `log.pull300K_v1ms` | `lmp_serial -var vel 0.01 -var nsteps 1000000 -var ave_n 500 -var tag v1ms -in in.cu_pull_300K -log log.pull300K_v1ms` | `2:30:54` |
| `04_lammps_bars` | `log.bar0K_L10nm` | `lmp_serial -var Lnm 10 -var du 0.02 -var nsteps 750 -var dskip 75 -in in.bar_0K_pull -log log.bar0K_L10nm` | `0:22:54` |
| `04_lammps_bars` | `log.bar0K_L20nm` | `lmp_serial -var Lnm 20 -var du 0.04 -var nsteps 600 -var dskip 60 -in in.bar_0K_pull -log log.bar0K_L20nm` | `1:18:12` |
| `04_lammps_bars` | `log.bar0K_L20nm_cont` | `lmp_serial -var Lnm 20 -var u0 24.0 -var dE0 22.0653 -var du 0.05 -var nsteps 120 -var dskip 20 -in in.bar_0K_cont -log log.bar0K_L20nm_cont` | `0:22:42` |
| `04_lammps_bars` | `log.bar0K_L2nm` | `lmp_serial -var Lnm 2 -var du 0.02 -var nsteps 400 -var dskip 50 -in in.bar_0K_pull -log log.bar0K_L2nm` | `0:03:01` |
| `04_lammps_bars` | `log.bar0K_L40nm` | `lmp_serial -var Lnm 40 -var du 0.05 -var nsteps 840 -var dskip 84 -in in.bar_0K_pull -log log.bar0K_L40nm` | `5:25:05` |
| `04_lammps_bars` | `log.bar0K_L40nm_cont` | `lmp_serial -var Lnm 40 -var u0 42.0 -var dE0 34.9780 -var du 0.10 -var nsteps 150 -var dskip 25 -in in.bar_0K_cont -log log.bar0K_L40nm_cont` | `11:37:02` |
| `04_lammps_bars` | `log.bar0K_L5nm` | `lmp_serial -var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull -log log.bar0K_L5nm` | `0:12:52` |
| `04_lammps_bars` | `log.bar0K_L5nm_2x2` | `lmp_serial -var Lnm 5 -var du 0.02 -var nsteps 550 -var dskip 50 -in in.bar_0K_pull_2x2 -log log.bar0K_L5nm_2x2` | `0:26:25` |
| `04_lammps_bars` | `log.bar300K_L10nm_v10ms` | `lmp_serial -var Lnm 10 -var vel 0.10 -var nsteps 180000 -var ave_n 50 -var seed 492845 -var tag L10nm_v10ms -in in.bar_300K_pull -log log.bar300K_L10nm_v10ms` | `0:12:04` |
| `04_lammps_bars` | `log.bar300K_L20nm_cont` | `lmp_serial -var Lnm 20 -var nsteps 105000 -var ave_n 100 -in in.bar_300K_cont -log log.bar300K_L20nm_cont` | `0:14:09` |
| `04_lammps_bars` | `log.bar300K_L20nm_v10ms` | `lmp_serial -var Lnm 20 -var vel 0.10 -var nsteps 280000 -var ave_n 100 -var seed 492845 -var tag L20nm_v10ms -in in.bar_300K_pull -log log.bar300K_L20nm_v10ms` | `0:35:19` |
| `04_lammps_bars` | `log.bar300K_L40nm_cont` | `lmp_serial -var Lnm 40 -var nsteps 150000 -var ave_n 150 -in in.bar_300K_cont -log log.bar300K_L40nm_cont` | `0:32:42` |
| `04_lammps_bars` | `log.bar300K_L40nm_v10ms` | `lmp_serial -var Lnm 40 -var vel 0.10 -var nsteps 480000 -var ave_n 150 -var seed 492845 -var tag L40nm_v10ms -in in.bar_300K_pull -log log.bar300K_L40nm_v10ms` | `2:27:13` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms` | `0:05:23` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_2x2` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_2x2 -in in.bar_300K_pull_2x2 -log log.bar300K_L5nm_v10ms_2x2` | `0:23:26` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_4x4` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 492845 -var tag L5nm_v10ms_4x4 -in in.bar_300K_pull_4x4 -log log.bar300K_L5nm_v10ms_4x4` | `1:19:49` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_dt0p5` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 492845 -var tag L5nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L5nm_v10ms_dt0p5` | `0:16:09` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s2` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 918273 -var tag L5nm_v10ms_s2 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s2` | `0:06:12` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s3` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 135791 -var tag L5nm_v10ms_s3 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s3` | `0:20:39` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s4` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 246802 -var tag L5nm_v10ms_s4 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s4` | `0:18:29` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s5` | `lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 120000 -var ave_n 50 -var seed 774411 -var tag L5nm_v10ms_s5 -in in.bar_300K_pull -log log.bar300K_L5nm_v10ms_s5` | `0:05:30` |
| `04_lammps_bars` | `log.bar300K_L5nm_v1ms` | `lmp_serial -var Lnm 5 -var vel 0.01 -var nsteps 1200000 -var ave_n 500 -var seed 492845 -var tag L5nm_v1ms -in in.bar_300K_pull -log log.bar300K_L5nm_v1ms` | `0:45:01` |

## 3. Simulacoes Abaqus/Standard 2023 (Maquina B)

| Job | Comando | Estado / Nota | CPU (s) | Wallclock (s) |
| :--- | :--- | :--- | :---: | :---: |
| `bar0K_L10nm_bilin` | `abaqus job=bar0K_L10nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.5 | 0.0 |
| `bar0K_L10nm_xn` | `abaqus job=bar0K_L10nm_xn interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar0K_L1nm_bilin` | `abaqus job=bar0K_L1nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar0K_L1nm_xn` | `abaqus job=bar0K_L1nm_xn interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar0K_L20nm_bilin` | `abaqus job=bar0K_L20nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.5 | 1.0 |
| `bar0K_L20nm_xn` | `abaqus job=bar0K_L20nm_xn interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar0K_L2nm_bilin` | `abaqus job=bar0K_L2nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar0K_L2nm_xn` | `abaqus job=bar0K_L2nm_xn interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar0K_L3nm_bilin` | `abaqus job=bar0K_L3nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar0K_L3nm_xn` | `abaqus job=bar0K_L3nm_xn interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar0K_L40nm_bilin` | `abaqus job=bar0K_L40nm_bilin interactive ask_delete=OFF` | INCOMPLETE (nao convergiu no pico) | 0.7 | 0.0 |
| `bar0K_L40nm_xn` | `abaqus job=bar0K_L40nm_xn interactive ask_delete=OFF` | COMPLETED | 0.6 | 0.0 |
| `bar0K_L5nm_bilin` | `abaqus job=bar0K_L5nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar0K_L5nm_xn` | `abaqus job=bar0K_L5nm_xn interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `bar300K1ms_L5nm_bilin` | `abaqus job=bar300K1ms_L5nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.3 | 0.0 |
| `bar300K1ms_L5nm_xn` | `abaqus job=bar300K1ms_L5nm_xn interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L10nm_xn` | `abaqus job=bar300K_L10nm_xn interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L20nm_xn` | `abaqus job=bar300K_L20nm_xn interactive ask_delete=OFF` | COMPLETED | 0.6 | 1.0 |
| `bar300K_L2nm_bilin` | `abaqus job=bar300K_L2nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar300K_L2nm_xn` | `abaqus job=bar300K_L2nm_xn interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L3nm_bilin` | `abaqus job=bar300K_L3nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `bar300K_L3nm_xn` | `abaqus job=bar300K_L3nm_xn interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L40nm_xn` | `abaqus job=bar300K_L40nm_xn interactive ask_delete=OFF` | COMPLETED | 0.6 | 1.0 |
| `bar300K_L5nm_bilin` | `abaqus job=bar300K_L5nm_bilin interactive ask_delete=OFF` | COMPLETED | 0.4 | 1.0 |
| `bar300K_L5nm_xn` | `abaqus job=bar300K_L5nm_xn interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `gci_free_M1` | `abaqus job=gci_free_M1 interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.3 | 1.0 |
| `gci_free_M2` | `abaqus job=gci_free_M2 interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.4 | 1.0 |
| `gci_free_M3` | `abaqus job=gci_free_M3 interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.4 | 0.0 |
| `gci_free_r2_M1` | `abaqus job=gci_free_r2_M1 interactive ask_delete=OFF` | COMPLETED (GCI usa pico; pos-pico fora de G_dmd) | 0.3 | 1.0 |
| `gci_free_r2_M2` | `abaqus job=gci_free_r2_M2 interactive ask_delete=OFF` | COMPLETED (GCI usa pico; pos-pico fora de G_dmd) | 0.3 | 0.0 |
| `gci_free_r2_M3` | `abaqus job=gci_free_r2_M3 interactive ask_delete=OFF` | COMPLETED | 0.5 | 0.0 |
| `gci_pbc_M1` | `abaqus job=gci_pbc_M1 interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.4 | 0.0 |
| `gci_pbc_M3` | `abaqus job=gci_pbc_M3 interactive ask_delete=OFF` | COMPLETED (substituido por gci_*_r2_M*) | 0.6 | 1.0 |
| `gci_pbc_r2_M1` | `abaqus job=gci_pbc_r2_M1 interactive ask_delete=OFF` | COMPLETED | 0.4 | 0.0 |
| `gci_pbc_r2_M2` | `abaqus job=gci_pbc_r2_M2 interactive ask_delete=OFF` | COMPLETED | 0.6 | 0.0 |
| `gci_pbc_r2_M3` | `abaqus job=gci_pbc_r2_M3 interactive ask_delete=OFF` | COMPLETED | 0.8 | 1.0 |
| `verif_c3d8_ortho` | `abaqus job=verif_c3d8_ortho interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `verif_coh_bilin` | `abaqus job=verif_coh_bilin interactive ask_delete=OFF` | COMPLETED | 0.3 | 1.0 |
| `verif_coh_xn` | `abaqus job=verif_coh_xn interactive ask_delete=OFF` | COMPLETED | 0.1 | 0.0 |

**Total Abaqus (39 jobs):** CPU = 0.3 min | Wallclock = 0.3 min.
