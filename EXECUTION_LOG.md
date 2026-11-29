# Registo de Execucao (Execution Log) - Projeto C1 Cu Sigma5(310)[001]

## 1. Maquinas e Software

| Componente | Maquina A (LAMMPS + Python) | Maquina B (Abaqus) |
| :--- | :--- | :--- |
| Sistema | MacBook Air (macOS 14.8.9, x86_64) | Desktop Windows 64-bit |
| CPU / RAM | Intel Core i5 1.6 GHz / 8 GB | Intel Core i7-3667U 2.00 GHz / 8 GB |
| Software | LAMMPS (23 Jun 2022 - Update 1, `lmp_serial`); Python 3 | Abaqus/Standard 2023 (FlexNet IST) |

## 2. Simulacoes LAMMPS (Maquina A)

| Pasta | Log | Wallclock |
| :--- | :--- | :---: |
| `01_lammps_bulk` | `log.cu_bulk_0K` | `0:00:01` |
| `01_lammps_bulk` | `log.cu_c44_300K` | `0:33:35` |
| `01_lammps_bulk` | `log.cu_delta_check_0K` | `0:00:01` |
| `01_lammps_bulk` | `log.cu_elastic_300K` | `0:48:14` |
| `01_lammps_bulk` | `log.cu_npt_300K` | `0:07:45` |
| `01_lammps_bulk` | `log.cu_nve_check` | `0:05:19` |
| `02_lammps_gb_310` | `log.cu_gb_grid` | `0:47:34` |
| `02_lammps_gb_310` | `log.cu_gb_verify` | `0:00:30` |
| `02_lammps_gb_310` | `log.cu_surf_310` | `0:00:01` |
| `03_lammps_czm_pull` | `log.gb_eq_300K` | `0:01:37` |
| `03_lammps_czm_pull` | `log.gb_eq_300K_v2` | `N/A` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob05` | `0:01:28` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob08` | `0:02:05` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob11` | `0:02:53` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob15` | `0:04:12` |
| `03_lammps_czm_pull` | `log.pull0K_Hmob25` | `0:06:35` |
| `03_lammps_czm_pull` | `log.pull300K_v10ms` | `0:05:54` |
| `03_lammps_czm_pull` | `log.pull300K_v1ms` | `2:30:54` |
| `04_lammps_bars` | `log.bar0K_L10nm` | `0:22:54` |
| `04_lammps_bars` | `log.bar0K_L20nm` | `1:18:12` |
| `04_lammps_bars` | `log.bar0K_L20nm_cont` | `0:22:42` |
| `04_lammps_bars` | `log.bar0K_L2nm` | `0:03:01` |
| `04_lammps_bars` | `log.bar0K_L40nm` | `5:25:05` |
| `04_lammps_bars` | `log.bar0K_L40nm_cont` | `11:37:02` |
| `04_lammps_bars` | `log.bar0K_L5nm` | `0:12:52` |
| `04_lammps_bars` | `log.bar0K_L5nm_2x2` | `0:26:25` |
| `04_lammps_bars` | `log.bar300K_L10nm_v10ms` | `0:12:04` |
| `04_lammps_bars` | `log.bar300K_L20nm_cont` | `0:14:09` |
| `04_lammps_bars` | `log.bar300K_L20nm_v10ms` | `0:35:19` |
| `04_lammps_bars` | `log.bar300K_L40nm_cont` | `0:32:42` |
| `04_lammps_bars` | `log.bar300K_L40nm_v10ms` | `2:27:13` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms` | `0:05:23` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_2x2` | `1:19:49` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s2` | `0:06:12` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s3` | `0:20:39` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s4` | `0:18:29` |
| `04_lammps_bars` | `log.bar300K_L5nm_v10ms_s5` | `0:05:30` |
| `04_lammps_bars` | `log.bar300K_L5nm_v1ms` | `0:45:01` |

## 3. Simulacoes Abaqus/Standard 2023 (Maquina B)

| Job | Estado | CPU (s) | Wallclock (s) |
| :--- | :---: | :---: | :---: |
| `bar0K_L10nm_bilin` | `COMPLETED` | 0.5 | 0.0 |
| `bar0K_L10nm_xn` | `COMPLETED` | 0.3 | 1.0 |
| `bar0K_L1nm_bilin` | `COMPLETED` | 0.4 | 0.0 |
| `bar0K_L1nm_xn` | `COMPLETED` | 0.3 | 1.0 |
| `bar0K_L20nm_bilin` | `COMPLETED` | 0.5 | 1.0 |
| `bar0K_L20nm_xn` | `COMPLETED` | 0.4 | 1.0 |
| `bar0K_L2nm_bilin` | `COMPLETED` | 0.3 | 1.0 |
| `bar0K_L2nm_xn` | `COMPLETED` | 0.3 | 0.0 |
| `bar0K_L3nm_bilin` | `COMPLETED` | 0.4 | 0.0 |
| `bar0K_L3nm_xn` | `COMPLETED` | 0.3 | 0.0 |
| `bar0K_L40nm_bilin` | `INCOMPLETE` | 0.7 | 0.0 |
| `bar0K_L40nm_xn` | `COMPLETED` | 0.6 | 0.0 |
| `bar0K_L5nm_bilin` | `COMPLETED` | 0.3 | 0.0 |
| `bar0K_L5nm_xn` | `COMPLETED` | 0.3 | 1.0 |
| `bar300K1ms_L5nm_bilin` | `COMPLETED` | 0.3 | 0.0 |
| `bar300K1ms_L5nm_xn` | `COMPLETED` | 0.4 | 1.0 |
| `bar300K_L10nm_xn` | `COMPLETED` | 0.4 | 1.0 |
| `bar300K_L20nm_xn` | `COMPLETED` | 0.6 | 1.0 |
| `bar300K_L2nm_bilin` | `COMPLETED` | 0.4 | 0.0 |
| `bar300K_L2nm_xn` | `COMPLETED` | 0.4 | 1.0 |
| `bar300K_L3nm_bilin` | `COMPLETED` | 0.4 | 0.0 |
| `bar300K_L3nm_xn` | `COMPLETED` | 0.4 | 1.0 |
| `bar300K_L40nm_xn` | `COMPLETED` | 0.6 | 1.0 |
| `bar300K_L5nm_bilin` | `COMPLETED` | 0.4 | 1.0 |
| `bar300K_L5nm_xn` | `COMPLETED` | 0.4 | 0.0 |
| `gci_free_M1` | `COMPLETED` | 0.3 | 1.0 |
| `gci_free_M2` | `COMPLETED` | 0.4 | 1.0 |
| `gci_free_M3` | `COMPLETED` | 0.4 | 0.0 |
| `gci_free_r2_M1` | `COMPLETED` | 0.3 | 1.0 |
| `gci_free_r2_M2` | `COMPLETED` | 0.3 | 0.0 |
| `gci_free_r2_M3` | `COMPLETED` | 0.5 | 0.0 |
| `gci_pbc_M1` | `COMPLETED` | 0.4 | 0.0 |
| `gci_pbc_M3` | `COMPLETED` | 0.6 | 1.0 |
| `gci_pbc_r2_M1` | `COMPLETED` | 0.4 | 0.0 |
| `gci_pbc_r2_M2` | `COMPLETED` | 0.6 | 0.0 |
| `gci_pbc_r2_M3` | `COMPLETED` | 0.8 | 1.0 |
| `verif_c3d8_ortho` | `COMPLETED` | 0.3 | 1.0 |
| `verif_coh_bilin` | `COMPLETED` | 0.3 | 1.0 |
| `verif_coh_xn` | `COMPLETED` | 0.1 | 0.0 |

**Total Abaqus (39 jobs):** CPU = 0.3 min | Wallclock = 0.3 min.
