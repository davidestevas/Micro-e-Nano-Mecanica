# Multiscale Fracture of Cu $\Sigma 5(310)[001]$ Bicrystals (Project C1)

Projeto de **Micro e Nano Mecânica** — Mestrado em Engenharia Mecânica, Instituto Superior Técnico (Universidade de Lisboa), 2026/2027.

Estudo multiescala da fratura intergranular em Modo I de bicristais simétricos de cobre ($\mathrm{Cu}\;\Sigma 5(310)[001]$) a **0 K** e **300 K**, estabelecendo a ponte entre simulações atomísticas (**LAMMPS**, potencial EAM de Mishin et al., 2001) e modelos tridimensionais de Elementos Finitos com elementos coesivos (**Abaqus/Standard 2023**, leis Bilinear com *fillet* $C^1$ de $10\text{--}20\%$ e Xu–Needleman via `SOFTENING=TABULAR` + método de Riks).

---

## Principais Resultados

| Propriedade / Benchmark | 0 K (MS / FE) | 300 K (MD / FE, 10 m/s) |
| :--- | :--- | :--- |
| Parâmetro de rede $a$ | $3.6149\;\text{\AA}$ | $3.6319\;\text{\AA}$ |
| Constantes elásticas ($C_{11}, C_{12}, C_{44}$) | $169.92,\;122.63,\;76.21\;\text{GPa}$ | $163.89,\;120.15,\;71.68\;\text{GPa}$ |
| Módulo uniaxial $[310]$ ($M_{[310]}$ / $E_{[310]}$) | $177.73$ / $81.47\;\text{GPa}$ | $171.19$ / $75.72\;\text{GPa}$ |
| Energias interfaciais ($\gamma_s, \gamma_{\text{GB}}, W_{\text{sep}}$) | $1.5156,\;0.9048,\;2.1265\;\text{J/m}^2$ | — |
| Lei CZM extraída ($t_0$, $G_c$) | $15.70\;\text{GPa}$, $2.127\;\text{J/m}^2$ ($0.015\%$) | $15.30 \pm 0.53\;\text{GPa}$, $3.05 \pm 0.31\;\text{J/m}^2$ ($N=3$) |
| *Bracket* $L_{\text{snap}}$ (LAMMPS) | $1.06 < L_{\text{snap}} < 1.23\;\text{nm}$ (analítico: $1.12$) | $2.04 < L_{\text{snap}} < 5.09\;\text{nm}$ |
| *Bracket* $L_{\text{snap}}$ (Abaqus XN) | $1.50 < L_{\text{snap}} < 1.60\;\text{nm}$ (analítico: $1.53$) | $2.10 < L_{\text{snap}} < 2.20\;\text{nm}$ (analítico: $2.19$) |
| *Bracket* $L_{\text{snap}}$ (Abaqus Bilinear) | $2.60 < L_{\text{snap}} < 2.70\;\text{nm}$ (fillet 10\%: $2.71$) | $3.70 < L_{\text{snap}} < 3.80\;\text{nm}$ (fillet 15\%: $3.81$) |
| Desvio FE–MD em $t_{\text{peak}}$ ($L = 2\text{--}40\;\text{nm}$) | $-1.0\%$ a $-3.9\%$ (XN e Bilinear) | $-1.4\%$ a $+0.6\%$ (vs.\ média 3 sementes) |
| Desvio FE–MD em $u_{\text{peak}}$ (`NLGEOM=NO`) | $-22.1\%$ a $-29.1\%$ (`NLGEOM=YES`: $+4\%$) | $-23.0\%$ a $-32.5\%$ ($\Delta t \le 0.5\;\text{fs}$: $-35\%$ a $-36\%$) |
| Anarmonicidade cristal puro $[310]$ ($M_{\text{sec}}$) | $136.76\;\text{GPa}$ a $\sigma = 16.23\;\text{GPa}$ ($-23.0\%$) | $118.85$ / $113.30\;\text{GPa}$ ($\varepsilon = 12\%$ / $13\%$) |
| Convergência de malha FE (GCI, $r = 2.0$) | $\mathrm{GCI}_{21} = 0.033\%$ (PBC); $0.060\%$ ($p = 2.02$, livre) | — |
| Convergência temporal MD ($L=5\;\text{nm}$, $N=3$) | Drift NVE $10^{-8}$ ($p = 1.96$) | $u_{\text{peak}} = 0.756$ ($1\;\text{fs}$) $\to 0.841$ ($0.5\;\text{fs}$) $\to 0.822\;\text{nm}$ ($0.25\;\text{fs}$) |
| Escalamento lateral ($1\times 1 \to 4\times 4$) | Invariante ($-0.7\%$ em $2\times 2$) | $-6.8\%$ ($2\times 2$), $-12.2\%$ ($4\times 4$), $t \propto A^{-0.047}$ |

---

## Estrutura do Repositório

```text
.
├── 00_potentials/       # Potencial interatómico EAM Cu (Mishin et al., 2001)
├── 01_lammps_bulk/      # Calibração elástica (0 K, 300 K), NPT, verificação NVE e ensaio anarmónico cristal puro [310]
├── 02_lammps_gb_310/    # Superfície (310) e fronteira Sigma5(310)[001]; pesquisa em grelha 10x10 x 4 cutoffs (400 cfg)
├── 03_lammps_czm_pull/  # Extração CZM a 0 K (8 espessuras Hmob05–Hmob25) e 300 K (1 m/s; 10 m/s com 3 sementes)
├── 04_lammps_bars/      # Barras bicristal L=2–40 nm (0 K e 300 K), 5 sementes, dt=1.0/0.5/0.25 fs (3 sementes), 2x2 e 4x4
├── 05_python_bridge/    # compute_stats.py, fracture_diagnostics.py, calibração CZM (JSON) e geração das 7 figuras finais
├── 06_abaqus_bars/      # Modelos 3D Abaqus 2023 (.inp, .py, CSVs, GCI r=2, NLGEOM=YES, brackets 0 K/300 K, SDEG e tempos .msg)
├── 08_report/           # Relatório LaTeX final (main.tex, Abstract, Chapters 1–4, Conclusion, References), figs/ e ovito_frames/
├── EXECUTION_LOG.md     # Registo cronológico completo de todas as execuções LAMMPS, Abaqus e Python
└── requirements.txt     # Dependências Python
```

---

## Requisitos de Software

- **LAMMPS** (`lmp_serial` ou `lmp`, compilado com pacote `MANYBODY` para EAM).
- **Abaqus/Standard 2023** (executado em Windows 64-bit com `abaqus python` para geração de `.inp` e extração de `.odb`/`.msg`).
- **Python 3.9+** com as dependências listadas em `requirements.txt` (`numpy`, `matplotlib`, `pillow`).
- **OVITO** (para renderização das configurações atómicas em `08_report/ovito_frames/`).
- **LaTeX / Overleaf** (compilação de `08_report/main.tex`).

Instalação das dependências Python:

```bash
pip install -r requirements.txt
```

---

## Reprodução do Fluxo de Trabalho

Todos os comandos abaixo assumem a execução a partir da **raiz do repositório**.

### 1. Estatísticas centralizadas e diagnóstico atómico (Python)

Recalcula todos os indicadores do relatório a partir dos ficheiros brutos (sem valores *hardcoded*) e gera `05_python_bridge/all_computed_stats.json` e `05_python_bridge/fracture_diagnostics_summary.json`:

```bash
python3 05_python_bridge/fracture_diagnostics.py
python3 05_python_bridge/compute_stats.py
```

### 2. Regeneração das 7 figuras do relatório (`08_report/figs/`)

```bash
python3 05_python_bridge/make_figs_final_a.py
python3 05_python_bridge/make_figs_final_b.py
python3 05_python_bridge/make_figs_final_c.py
```

### 3. Simulações Abaqus e extração de tempos (Windows / PowerShell)

A geração das malhas 3D, a extração das curvas de Riks e o cálculo dos tempos reais de CPU/wallclock (a partir do bloco `JOB TIME SUMMARY` dos ficheiros `.msg`) estão em `06_abaqus_bars/`:

```powershell
cd 06_abaqus_bars
abaqus python make_bar_inp.py
abaqus python extract_bar_odb.py
abaqus python extract_timings.py
```

### 4. Compilação e empacotamento do relatório LaTeX (`08_report/`)

```bash
cd 08_report
zip -r MNM_Report_C1_Overleaf.zip main.tex Abstract.tex Chapter_1.tex Chapter_2.tex Chapter_3.tex Chapter_4.tex Conclusion.tex References.tex figs/ imagens/
```

---

## Documentação Adicional

- **`EXECUTION_LOG.md`**: registo detalhado de todas as fases, parâmetros de entrada, sementes aleatórias, verificações de convergência e tempos de computação.
- **`08_report/main.tex`**: relatório final completo pronto a compilar em Overleaf ou `pdflatex`.