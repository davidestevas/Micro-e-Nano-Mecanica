# Multiscale Fracture of Cu Σ5(310)[001] Bicrystals (Project C1)

[![Course](https://img.shields.io/badge/IST-Micro%20%26%20Nano%20Mechanics-009DE0)]()
[![Atomistics](https://img.shields.io/badge/LAMMPS-Mishin%20EAM%202001-2E7D32)]()
[![Continuum](https://img.shields.io/badge/Abaqus%2FStandard-2023%20(COH3D8%20%2B%20Riks)-1565C0)]()
[![Reproducibility](https://img.shields.io/badge/Python%203-Zero%20Hardcoded%20Stats-F57C00)]()

Projeto de **Micro e Nano Mecânica** — Mestrado em Engenharia Mecânica, Instituto Superior Técnico (Universidade de Lisboa), 2026/2027.

---

## 1. Visão Geral e Objetivo Científico

Este repositório implementa e verifica uma cadeia multiescala **atomístico → contínuo** para a fratura intergranular em **Modo I** de bicristais de cobre (Cu) com fronteira de grão simétrica de inclinação Σ5(310)[001] a **0 K** e **300 K**.

O estudo responde à questão central do Projeto C1: *em que medida uma lei coesiva tração–separação extraída à escala nanométrica reproduz a fratura de barras bicristalinas completas em Elementos Finitos (FE), onde falha a aproximação contínua linear e como escalam os parâmetros para interfaces micrométricas?*

### Fluxo de Trabalho Multiescala

```text
[1. LAMMPS — Calibração]           [2. LAMMPS — Extração CZM]
  Bulk Cu (0 K & 300 K)              Lajes curtas (L_mob < L_snap)
  NVE drift & Cristal puro [310]     0 K (MS) e 300 K (1 & 10 m/s, 3 sementes)
  Pesquisa GB (400 configs)                 │
                 │                          ▼
                 └────────────► [3. Python Bridge (JSON)]
                                  Calibração Bilinear (fillet C1 10-20%) & Xu-Needleman
                                  compute_stats.py + fracture_diagnostics.py
                                            │
                 ┌──────────────────────────┴──────────────────────────┐
                 ▼                                                     ▼
[4. LAMMPS — Barras Benchmark]                       [5. Abaqus/Standard 2023 — FE 3D]
  L = 2..40 nm (0 K & 300 K)                           C3D8 ortotrópico (*ORIENTATION)
  5 sementes, dt = 1.0/0.5/0.25 fs                     COH3D8 (SOFTENING=TABULAR) + Riks
  Secções 1x1, 2x2 e 4x4 + OVITO                       GCI (r=2), NLGEOM=YES, brackets L_snap
```

---

## 2. Principais Resultados Quantitativos

### 2.1 Calibração do Bulk, Interface Σ5(310)[001] e Leis Coesivas (CZM)

| Grandeza | 0 K (MS) | 300 K (MD) | Notas / Verificação |
| :--- | :---: | :---: | :--- |
| Parâmetro de rede *a* (Å) | 3.6149 | 3.6319 | Expansão térmica +0.47% (NPT) |
| *C*<sub>11</sub>, *C*<sub>12</sub>, *C*<sub>44</sub> (GPa) | 169.92, 122.63, 76.21 | 163.89 ± 0.29, 120.15 ± 0.24, 71.68 ± 0.20 | Razão de Zener *A* = 3.28 |
| Módulo restrito *M*<sub>[310]</sub> / Young *E*<sub>[310]</sub> (GPa) | 177.73 / 81.47 | 171.19 / 75.72 | Forte anisotropia cúbica (PBC vs. faces livres) |
| Energias interfaciais (J/m²) | γ<sub>s</sub> = 1.5156, γ<sub>GB</sub> = 0.9048 | — | *W*<sub>sep</sub> = 2γ<sub>s</sub> − γ<sub>GB</sub> = 2.1265 J/m² |
| Lei CZM: *t*<sub>0</sub> (GPa) / *G*<sub>c</sub> (J/m²) | 15.70 / 2.127 | 15.30 ± 0.53 / 3.05 ± 0.31 (10 m/s, *N* = 3) | 0 K fecha *W*<sub>sep</sub> a 0.015%; 300 K 1 m/s: 15.03 / 3.063 |
| Conservação NVE (Δ*t* = 1.0 → 0.5 fs) | — | Drift 7.3 × 10<sup>−8</sup> → 1.5 × 10<sup>−8</sup> | Razão *H* = 6.9 × 10<sup>−9</sup>; ordem Verlet *p* = 1.96 |

### 2.2 Limiares de Instabilidade *Snap-Back* (*L*<sub>snap</sub>, PBC Lateral)

| Modelo / Temperatura | Intervalo Simulado (nm) | Previsão Analítica (nm) | Relação com ℓ<sub>cz</sub> = *M* *G*<sub>c</sub> / *t*<sub>0</sub>² |
| :--- | :---: | :---: | :--- |
| LAMMPS MS (0 K) | 1.06 < *L*<sub>snap</sub> < 1.23 | 1.12 | 0.73 ℓ<sub>cz</sub> |
| Abaqus Xu–Needleman (0 K) | 1.50 < *L*<sub>snap</sub> < 1.60 | 1.53 | 1.00 ℓ<sub>cz</sub> (identidade exata) |
| Abaqus Bilinear (0 K, *fillet* 10%) | 2.60 < *L*<sub>snap</sub> < 2.70 | 2.71 (canto vivo: 2.74) | 1.77 ℓ<sub>cz</sub> (concordância 0.3%) |
| LAMMPS MD (300 K, 10 m/s) | 2.04 < *L*<sub>snap</sub> < 5.09 | ~2.2 (pontes atómicas) | Gradual em 2.04 nm; abrupto em 5.09 nm |
| Abaqus Xu–Needleman (300 K, 10 m/s) | 2.10 < *L*<sub>snap</sub> < 2.20 | 2.19 | 1.00 ℓ<sub>cz</sub> (identidade exata) |
| Abaqus Bilinear (300 K, 10 m/s, *fillet* 15%) | 3.70 < *L*<sub>snap</sub> < 3.80 | 3.81 (canto vivo: 3.89) | 1.74 ℓ<sub>cz</sub> (concordância 0.3%) |

### 2.3 Benchmark Barras (*L* = 2–40 nm), Verificação e Ponte para a Escala Micrométrica

- **Tensão de pico (*t*<sub>peak</sub>):** Abaqus (XN e Bilinear) reproduz o LAMMPS dentro de **−1.0% a −3.9% a 0 K** e dentro de **−1.4% a +0.6% a 300 K** face à média das 3 sementes (15.30 GPa); calibrando apenas à semente 1 (15.91 GPa) o desvio é +2.5% a +5.6%.
- **Decomposição do desvio em *u*<sub>peak</sub> (0 K):** O FE linear (`NLGEOM=NO`) subestima *u*<sub>peak</sub> em 22.1–25.5% (XN). O ensaio independente de um monocristal puro [310] mostra amolecimento secante para *M*<sub>sec</sub> = 136.76 GPa a σ<sub>zz</sub> = 16.23 GPa (ε = 11.87%, −23.05% face a *M*<sub>0</sub>), decompondo multiplicativamente o desvio de 25.5% em **3.3% de resistência ⊕ 23.0% de não-linearidade do bulk** (≈ 4 pontos percentuais cinemáticos via `NLGEOM=YES` e ≈ 19 pontos de anarmonicidade material EAM).
- **Convergência de malha FE (GCI, *r* = 2.0, *L* = 5 nm, 0 K):** GCI<sub>21</sub> = 0.033% (*p* = 1.55, PBC) e GCI<sub>21</sub> = 0.060% (*p* = 2.02, faces livres).
- **Passo de tempo a 300 K (*L* = 5 nm, 3 sementes emparelhadas):** *u*<sub>peak</sub> sobe de 0.756 ± 0.036 nm (Δ*t* = 1.0 fs) para 0.841 ± 0.031 nm (0.5 fs) e converge em 0.822 ± 0.062 nm (0.25 fs; diferença 0.48σ). A amostra agrupada Δ*t* ≤ 0.5 fs (0.831 ± 0.045 nm, *n* = 6) difere 2.52σ das 5 sementes a 1.0 fs (0.772 ± 0.033 nm), alargando o desvio FE–MD em *L* = 5 nm para −35.6%.
- **Efeito de área lateral e renormalização de Nguyen–Ortiz:** A 300 K (*L* = 5 nm), expandir a secção (1×1 → 2×2 → 4×4) reduz *t*<sub>peak</sub> em −6.8% e −12.2% (*t* ∝ *A*<sup>−0.047</sup>, nucleação localizada de embrião de fenda). A renormalização elástica para 1–10 µm (*N* ≈ 1.7 × 10<sup>4</sup>–1.7 × 10<sup>5</sup> planos (310)) preserva *G*<sub>c</sub> = 2.13 J/m² e prevê uma tensão coesiva efetiva σ<sub>c,eff</sub> ≈ 118.5 / √*N* GPa = 0.29–0.90 GPa, evidenciando que resistências de engenharia de ~50 MPa (como na referência vidro–epóxi do Projeto A3) resultam de defeitos microestruturais pré-existentes.

---

## 3. Estrutura do Repositório

```text
.
├── 00_potentials/                 # Potencial interatómico EAM Cu (Cu_mishin1.eam.alloy)
├── 01_lammps_bulk/                # C_ij (0 K & 300 K), NPT, NVE drift e cristal puro [310] anarmónico
├── 02_lammps_gb_310/              # Superfície (310), grelha 10x10 x 4 cutoffs (400 configs) e H=40 vs 80 A
├── 03_lammps_czm_pull/            # Extração CZM 0 K (Hmob05..25 + Hmob11p6/12p4/13p2) e 300 K (1 m/s; 3 sementes 10 m/s)
├── 04_lammps_bars/                # Barras L=2..40 nm (0 K & 300 K), 5 sementes, dt=1.0/0.5/0.25 fs e secções 2x2/4x4
├── 05_python_bridge/              # Calibração CZM, análise estatística, diagnósticos atómicos e scripts das figuras
│   ├── analyze_czm_300K.py        # Calibração Bilinear & Xu-Needleman a 300 K
│   ├── compute_stats.py           # Estatísticas centralizadas -> all_computed_stats.json
│   ├── fracture_diagnostics.py    # Degrau de 4 átomos, átomos transferidos, gaps 3D e frames OVITO
│   ├── make_execution_log.py      # Gera EXECUTION_LOG.md diretamente dos logs reais
│   └── make_figs_final_{a,b,c}.py # Gera as 7 figuras vetoriais finais em 08_report/figs/
├── 06_abaqus_bars/                # Modelos 3D Abaqus/Standard 2023 (.inp, .py, CSVs, SDEG e tempos)
│   ├── make_bar_inp.py            # Gerador principal (C3D8 ortotrópico, COH3D8 tabular, PBC/livre, Riks)
│   ├── make_extra_abaqus.py       # Jobs NLGEOM=YES (L=5, 20 nm) e brackets 0 K (1.4-1.6 XN; 2.6-2.8 Bilin)
│   ├── make_bracket_300K.py       # Jobs brackets 300 K (2.1-2.3 XN; 3.7-3.9 Bilin)
│   ├── extract_new_history.py     # Extração de curvas Riks completas (RP U3 + LPF)
│   ├── extract_extra_abaqus.py    # Exportação do contorno de dano SDEG -> sdeg_free_M3.json
│   └── extract_timings.py         # Parser .msg (notação científica) -> abaqus_timings_new.csv
├── 08_report/                     # Código-fonte LaTeX final, figuras e snapshots OVITO
│   ├── main.tex                   # Documento mestre (Abstract, Chapters 1-4, Conclusion, References)
│   ├── figs/                      # 7 figuras finais (fig01..fig07_*.pdf)
│   ├── imagens/                   # Logótipos institucionais IST
│   └── ovito_frames/              # Ficheiros .lammpstrj e renders OVITO dos 4 mecanismos atómicos
├── EXECUTION_LOG.md               # Registo cronológico completo (55 LAMMPS + 53 Abaqus + 13 Python)
├── requirements.txt               # Dependências Python
└── README.md                      # Documentação do projeto
```

---

## 4. Ambiente Computacional e Requisitos

| Componente | Máquina A (LAMMPS + Python + OVITO) | Máquina B (Abaqus/Standard) |
| :--- | :--- | :--- |
| **Sistema Operativo** | macOS 14.8.9 (`x86_64`) | Windows 64-bit |
| **Hardware** | Intel Core i5 1.6 GHz, 8 GB RAM | Intel Core i7-3667U 2.00 GHz, 8 GB RAM |
| **Software Principal** | LAMMPS (`lmp_serial`), Python 3, OVITO | Abaqus/Standard 2023 |

Instalação das dependências Python a partir da raiz do repositório:

```bash
pip install -r requirements.txt
```

*(Bibliotecas principais: `numpy`, `matplotlib`, `Pillow`.)*

---

## 5. Guia de Reprodução Passo a Passo

Todos os comandos abaixo assumem execução a partir da **raiz do repositório**.

### Etapa 1 — Simulações Atomísticas (LAMMPS, Máquina A)
Os scripts `.in` e ficheiros de dados estão organizados sequencialmente em `01_lammps_bulk/` a `04_lammps_bars/`. Todos os comandos exatos (incluindo sementes, `zmob`, `nsteps` e tempos *wallclock*) estão documentados na Secção 2 de [`EXECUTION_LOG.md`](EXECUTION_LOG.md).

Exemplos representativos:
```bash
# Ensaio independente de anarmonicidade no monocristal puro [310] (0 K)
(cd 01_lammps_bulk && lmp_serial -in in.cu_anharmonic_310 -log log.cu_anharmonic_310)

# Extração CZM 0 K de referência (L_mob = 1.06 nm < L_snap)
(cd 03_lammps_czm_pull && lmp_serial -var zmob 5.5 -var tag Hmob11 -in in.cu_pull_0K -log log.pull0K_Hmob11)

# Barra 300 K (L = 5 nm, 10 m/s, dt = 0.5 fs, semente 1)
(cd 04_lammps_bars && lmp_serial -var Lnm 5 -var vel 0.10 -var nsteps 240000 -var ave_n 100 -var seed 492845 -var tag L5nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L5nm_v10ms_dt0p5)
```

### Etapa 2 — Modelos 3D de Elementos Finitos (Abaqus/Standard 2023, Máquina B)
No PowerShell em `06_abaqus_bars/`:
```powershell
# Gerar decks .inp (barras base, NLGEOM=YES e brackets 0 K / 300 K)
abaqus python make_bar_inp.py
abaqus python make_extra_abaqus.py
abaqus python make_bracket_300K.py

# Exemplo de execução de um job Riks e extração de tempos (.msg)
abaqus job=bar0K_L5nm_xn input=bar0K_L5nm_xn.inp interactive ask_delete=OFF
abaqus python extract_new_history.py
abaqus python extract_bracket_300K.py
abaqus python extract_timings.py
```

### Etapa 3 — Diagnósticos, Estatísticas Centralizadas e Figuras (Python)
Todos os números utilizados nos gráficos e tabelas são calculados programaticamente a partir dos ficheiros brutos (sem valores escritos à mão):

```bash
# 1. Diagnósticos atómicos, estatísticas centralizadas (JSON) e registo de execução
python3 05_python_bridge/fracture_diagnostics.py
python3 05_python_bridge/compute_stats.py
python3 05_python_bridge/make_execution_log.py

# 2. Regenerar todas as 7 figuras vetoriais finais em 08_report/figs/
python3 05_python_bridge/make_figs_final_a.py
python3 05_python_bridge/make_figs_final_b.py
python3 05_python_bridge/make_figs_final_c.py
```

### Etapa 4 — Empacotamento e Compilação do Relatório LaTeX
```bash
# Criar o arquivo único pronto para Overleaf (pdfLaTeX)
(cd 08_report && rm -f MNM_Report_C1_Overleaf_FINAL.zip && \
  zip -r MNM_Report_C1_Overleaf_FINAL.zip \
    main.tex Abstract.tex Chapter_1.tex Chapter_2.tex Chapter_3.tex \
    Chapter_4.tex Conclusion.tex References.tex figs/ imagens/)
```

---

### Etapa 5 — Corridas da revisão final (verificações em falta)

Fecham os *checks* comuns do enunciado (independência do passo de tempo e da semente) e a comparação do *snap-back* entre modelos.

| Bloco | O quê | Onde | Custo estimado |
| :--- | :--- | :--- | :--- |
| A | Lei coesiva 300 K, 10 m/s, Δ*t* = 0.5 fs, 3 sementes | `03_lammps_czm_pull/in.cu_pull_300K_dt0p5` | ~35 min |
| B | Barra *L* = 10 nm, 300 K, Δ*t* = 0.5 fs, 3 sementes | `04_lammps_bars/in.bar_300K_pull_dt0p5` | ~75 min |
| C | Barras *L* = 2, 3, 4 nm, 300 K, Δ*t* = 0.5 fs (intervalo de *snap-back* do MD) | `in.bar_0K_relax` + `in.bar_300K_pull_dt0p5` | ~25 min |
| D | Análise Python e novo `EXECUTION_LOG.md` (com tempos) | `analyze_czm_300K_seeds.py`, `analyze_bars_300K_dt0p5.py`, `make_tabulated_law.py` | < 1 min |
| E | Abaqus: 300 K com a média das 3 sementes + 0 K com a lei tabelada do MD (25 jobs) | `06_abaqus_bars/run_novas_abaqus.ps1` | ~20 min |

```bash
# Máquina A (raiz do repositório)
bash run_novas_corridas_C1.sh          # ou um bloco: bash run_novas_corridas_C1.sh A
```
```powershell
# Máquina B (06_abaqus_bars/), depois de copiar czm_300K_seeds_summary.json e czm_tab_0K.json
.\run_novas_abaqus.ps1
```
```bash
# De volta à Máquina A: tempos de todos os scripts e registo final
python3 05_python_bridge/run_python_timed.py --all
python3 05_python_bridge/make_execution_log.py
```
Os valores que dependem destas corridas estão marcados a vermelho no relatório com `\VAL{...}` (procurar `VAL{` nos `.tex` antes de compilar a versão final).

**Potencial:** `00_potentials/Cu_mishin1.eam.alloy` é o ficheiro da pasta `potentials/` da distribuição do LAMMPS (contribuído por G. Ziegenhain, 2007-10-12; Mishin *et al.*, PRB 63, 224106, 2001), sem alterações (MD5 `5a90c2602aacaf9a31283d7ea1f488a1`).

## 6. Rastreabilidade e Registo de Execução

O ficheiro [`EXECUTION_LOG.md`](EXECUTION_LOG.md) é gerado automaticamente por `05_python_bridge/make_execution_log.py` a partir dos logs reais em disco e documenta:
- **55 simulações LAMMPS** (com comandos e tempos *wallclock*);
- **39 jobs Abaqus base/GCI** (`abaqus_timings.csv`) + **14 jobs Abaqus de verificação** (`NLGEOM=YES` e *brackets* 0 K/300 K em `abaqus_timings_new.csv`: **593.0 s CPU / 646.0 s wallclock** lidos de `JOB TIME SUMMARY` nos `.msg`);
- **13 scripts Python** de calibração, verificação estatística, extração FE e geração de figuras.

---

## 7. Referências Principais

- **Mishin, Y. et al. (2001).** Structural stability and lattice defects in copper: *Ab initio*, tight-binding, and embedded-atom calculations. *Phys. Rev. B*, 63(22), 224106.
- **Xu, X.-P. & Needleman, A. (1993).** Void nucleation by inclusion debonding in a crystal matrix. *Model. Simul. Mater. Sci. Eng.*, 1(2), 111–132.
- **Yamakov, V. et al. (2006).** Molecular-dynamics simulation-based cohesive zone representation of intergranular fracture processes in aluminum. *J. Mech. Phys. Solids*, 54(9), 1899–1928.
- **Coffman, V. R. et al. (2008).** A comparison of finite element and atomistic modelling of fracture. *Model. Simul. Mater. Sci. Eng.*, 16(6), 065008.
- **Nguyen, O. & Ortiz, M. (2002).** Coarse-graining and renormalization of atomistic binding relations and universal macroscopic cohesive behavior. *J. Mech. Phys. Solids*, 50(8), 1727–1741.
- **Roache, P. J. (1994).** Perspective: A method for uniform reporting of grid refinement studies. *J. Fluids Eng.*, 116(3), 405–413.
- **Turon, A. et al. (2007).** An engineering solution for mesh size effects in the simulation of delamination using cohesive zone models. *Eng. Fract. Mech.*, 74(10), 1665–1682.