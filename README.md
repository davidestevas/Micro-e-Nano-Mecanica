# Multiscale Fracture of Cu $\Sigma 5(310)[001]$ Bicrystals (Project C1)

Projeto de **Micro e Nano Mecânica** (Mestrado em Engenharia Mecânica, Instituto Superior Técnico — Universidade de Lisboa, 2026/2027).

Estudo multiescala da fratura intergranular em Modo I de bicristais de cobre ($\mathrm{Cu}\;\Sigma 5(310)[001]$) a **0 K** e **300 K**, ligando simulações atomísticas (**LAMMPS**, potencial EAM Mishin et al., 2001) a modelos 3D de Elementos Finitos com elementos coesivos (**Abaqus/Standard 2023**, leis Bilinear com *fillet* $C^1$ e Xu–Needleman em `SOFTENING=TABULAR`, método de Riks).

## Estrutura do Repositório

* `00_potentials/` — Potencial interatómico EAM Cu (Mishin et al., 2001)
* `01_lammps_bulk/` — Constantes elásticas (0 K, 300 K), NPT, verificação NVE e anarmonicidade cristal puro [310]
* `02_lammps_gb_310/` — Superfície (310) e fronteira Sigma5(310), grelha 10x10 x 4 cutoffs (400 cfg)
* `03_lammps_czm_pull/` — Extração CZM 0 K (8 espessuras Hmob05–Hmob25) e 300 K (1 m/s; 10 m/s com 3 sementes)
* `04_lammps_bars/` — Barras bicristal L=2–40 nm (0 K, 300 K), 5 sementes, dt=1.0/0.5/0.25 fs (3 sementes), 2x2 e 4x4
* `05_python_bridge/` — `compute_stats.py`, `fracture_diagnostics.py`, calibração CZM (JSON) e scripts das figuras finais
* `06_abaqus_bars/` — Modelos 3D Abaqus 2023 (.inp, .py, CSVs, SDEG JSON, brackets L_snap 0 K/300 K, NLGEOM=YES, timings)
* `08_report/` — Relatório LaTeX final (Abstract, Chapters 1–4, Conclusion, References), `figs/` e `ovito_frames/`
* `EXECUTION_LOG.md` — Registo completo de todas as execuções LAMMPS, Abaqus e Python

## Reprodução Rápida

```zsh
python3 05_python_bridge/fracture_diagnostics.py
python3 05_python_bridge/compute_stats.py
python3 05_python_bridge/make_figs_final_a.py
python3 05_python_bridge/make_figs_final_b.py
python3 05_python_bridge/make_figs_final_c.py
cd "/Users/David/Desktop/UNI/Mestrado/2 ano/Micro e Nano Mecânica/MNM_Projeto_C1_Cu/08_report"
rm -f MNM_Report_C1_Overleaf_v4.zip
zip -r MNM_Report_C1_Overleaf_v4.zip main.tex Abstract.tex Chapter_1.tex Chapter_2.tex Chapter_3.tex Chapter_4.tex Conclusion.tex References.tex figs/ imagens/
ls -lh MNM_Report_C1_Overleaf_v4.zip
