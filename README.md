# Multiscale Study of Copper $\Sigma 5(310)[001]$ Bicrystal Fracture (0 K & 300 K)

Projeto de **Micro e Nano Mecânica** (Mestrado em Engenharia Mecânica, Instituto Superior Técnico — Universidade de Lisboa).

Estudo multiescala das propriedades elásticas e de fratura intergranular em Modo I de bicristais de cobre (Cu) com fronteira de grão simétrica $\Sigma 5(310)[001]$ a **0 K** e **300 K**, ligando simulações atomísticas (**LAMMPS**, potencial EAM Mishin 2001) a modelos 3D de Elementos Finitos com elementos coesivos (**Abaqus/Standard 2023**, leis Bilinear com *fillet* $C^1$ de $10\text{--}20\%$ e Xu–Needleman via `SOFTENING=TABULAR` + método de Riks).

## Estrutura do Repositório

```text
.
├── 00_potentials/       # Potencial interatómico EAM Cu (Mishin et al., 2001)
├── 01_lammps_bulk/      # C11, C12, C44 (0 K e 300 K), NVE drift, e ensaio anarmónico cristal puro [310]
├── 02_lammps_gb_310/    # Superfície (310), pesquisa em grelha 400 configs (0.3-0.9 d_nn) e Sigma5(310)
├── 03_lammps_czm_pull/  # Extração CZM 0 K (incl. bracket Hmob11p6/12p4/13p2) e 300 K (3 sementes a 10 m/s + 1 m/s)
├── 04_lammps_bars/      # Barras L=2..40 nm (0 K e 300 K), 5 sementes, dt=1.0/0.5/0.25 fs (3 sementes) e secções 2x2/4x4
├── 05_python_bridge/    # compute_stats.py (all_computed_stats.json), fracture_diagnostics.py e scripts das figuras finais
├── 06_abaqus_bars/      # Modelos 3D Abaqus 2023 (barras, GCI r=2, NLGEOM=YES, brackets 0 K e 300 K, SDEG e tempos .msg)
├── 08_report/           # Relatório final LaTeX (main.tex, Abstract, Chapters 1-4, Conclusion, References, figs/ e OVITO)
├── EXECUTION_LOG.md     # Registo cronológico de todas as simulações e verificações
└── requirements.txt     # Dependências Python