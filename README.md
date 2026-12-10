# Multiscale Fracture of Cu $\Sigma 5(310)[001]$ Bicrystals (Project C1)

Projeto de **Micro e Nano Mecânica** (Mestrado em Engenharia Mecânica, Instituto Superior Técnico — Universidade de Lisboa, 2026/2027).

Estudo multiescala da fratura intergranular em Modo I de bicristais de cobre ($\mathrm{Cu}\;\Sigma 5(310)[001]$) a **0 K** e **300 K**, ligando simulações atomísticas (**LAMMPS**, potencial EAM Mishin et al., 2001) a modelos 3D de Elementos Finitos com elementos coesivos (**Abaqus/Standard 2023**, leis Bilinear com *fillet* $C^1$ de $10\text{--}20\%$ e Xu–Needleman via `SOFTENING=TABULAR`, método de Riks).

## Máquinas e Software

- **Máquina A (LAMMPS + Python + OVITO):** MacBook Air (macOS 14.8.9, Intel Core i5 1.6 GHz, 8 GB RAM) — `lmp_serial`, Python 3 (`numpy`, `matplotlib`, `Pillow`), OVITO.
- **Máquina B (Abaqus/Standard):** Desktop Windows 64-bit (Intel Core i7-3667U 2.00 GHz, 8 GB RAM) — Abaqus/Standard 2023 (FlexNet IST).

## Estrutura do Repositório

- `00_potentials/` — Potencial EAM Cu (`Cu_mishin1.eam.alloy`, Mishin et al., 2001).
- `01_lammps_bulk/` — Calibração elástica $C_{11}, C_{12}, C_{44}$ (0 K, 300 K), equilíbrio NPT, verificação NVE ($\Delta t = 0.5, 1.0\;\text{fs}$) e ensaio independente de anarmonicidade no cristal puro $[310]$ (`in.cu_anharmonic_310`, `in.cu_anharmonic_310_300K`).
- `02_lammps_gb_310/` — Energia de superfície $(310)$, procura em grelha $10\times 10 \times 4$ cutoffs ($0.3\text{--}0.9\,d_{\mathrm{nn}}$, 400 configurações) e teste de espessura ($H = 40$ vs. $80\;\text{\AA}$).
- `03_lammps_czm_pull/` — Extração CZM a 0 K (8 espessuras `Hmob05`–`Hmob25`, incluindo *bracket* fino `Hmob11p6`, `Hmob12p4`, `Hmob13p2`) e a 300 K (1 m/s; 10 m/s com 3 sementes `v10ms`, `v10ms_s2`, `v10ms_s3`).
- `04_lammps_bars/` — Barras bicristalinas $L = 2\text{--}40\;\text{nm}$ a 0 K e 300 K (incluindo `bar300K_L2nm_v10ms`), 5 sementes em $L = 5\;\text{nm}$, convergência em passo de tempo com 3 sementes emparelhadas ($\Delta t = 1.0, 0.5, 0.25\;\text{fs}$) e escalamento lateral ($2\times 2$ a 0 K e 300 K; $4\times 4$ a 300 K).
- `05_python_bridge/` — `analyze_czm_300K.py`, `fracture_diagnostics.py` (`fracture_diagnostics_summary.json`), `compute_stats.py` (`all_computed_stats.json`), `make_execution_log.py` e scripts das figuras finais (`make_figs_final_a/b/c.py`).
- `06_abaqus_bars/` — Modelos 3D Abaqus/Standard 2023 (`make_bar_inp.py`, `make_extra_abaqus.py`, `make_bracket_300K.py`), barras $L = 1\text{--}40\;\text{nm}$, GCI ($r = 2.0$, PBC e faces livres), `NLGEOM=YES` ($L = 5, 20\;\text{nm}$), *brackets* apertados a 0 K (`L1p4`–`L1p6` XN; `L2p6`–`L2p8` Bilinear) e a 300 K (`L2p1`–`L2p3` XN; `L3p7`–`L3p9` Bilinear), contorno `SDEG` (`sdeg_free_M3.json`) e extração de tempos `.msg` (`extract_timings.py`, `abaqus_timings_new.csv`).
- `08_report/` — Código LaTeX final (`main.tex`, `Abstract.tex`, `Chapter_1.tex`–`Chapter_4.tex`, `Conclusion.tex`, `References.tex`), 7 figuras em `figs/` e snapshots em `ovito_frames/`.
- `EXECUTION_LOG.md` — Registo completo (máquina, comando e tempo) gerado automaticamente a partir dos logs reais por `make_execution_log.py`.

## Reprodução da Análise, Figuras e Relatório

A partir da raiz do repositório:

```zsh
# 1. Diagnósticos atómicos, estatísticas centralizadas (JSON) e registo de execução
python3 05_python_bridge/fracture_diagnostics.py
python3 05_python_bridge/compute_stats.py
python3 05_python_bridge/make_execution_log.py

# 2. Regenerar todas as 7 figuras do relatório (sem valores hardcoded)
python3 05_python_bridge/make_figs_final_a.py
python3 05_python_bridge/make_figs_final_b.py
python3 05_python_bridge/make_figs_final_c.py

# 3. Empacotar o código LaTeX final único para Overleaf
(cd 08_report && rm -f MNM_Report_C1_Overleaf_FINAL.zip && zip -r MNM_Report_C1_Overleaf_FINAL.zip main.tex Abstract.tex Chapter_1.tex Chapter_2.tex Chapter_3.tex Chapter_4.tex Conclusion.tex References.tex figs/ imagens/)