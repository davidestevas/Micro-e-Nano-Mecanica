#!/usr/bin/env bash
# Novas corridas LAMMPS do Projeto C1 (Maquina A). Executar na raiz do repositorio:
#   bash run_novas_corridas_C1.sh            # tudo (~3 h no i5 1.6 GHz, estimativa a partir dos tempos atuais)
#   bash run_novas_corridas_C1.sh A          # so um bloco (A, B, C ou D)
# Cada log.* guarda o "Total wall time"; make_execution_log.py le-o daqui.
set -euo pipefail
LMP=${LMP:-lmp_serial}
ROOT=$(cd "$(dirname "$0")" && pwd)
ONLY=${1:-ALL}
run() { [[ "$ONLY" == "ALL" || "$ONLY" == "$1" ]]; }

# A. Lei coesiva a 300 K, 10 m/s, dt = 0.5 fs, 3 sementes (mesmos restarts do grupo dt = 1 fs)
#    ~12 min cada. Verifica a convergencia em dt da lei que alimenta o Abaqus.
if run A; then
  cd "$ROOT/03_lammps_czm_pull"
  for s in "v2:v10ms_dt0p5" "s2:v10ms_dt0p5_s2" "s3:v10ms_dt0p5_s3"; do
    stag=${s%%:*}; vtag=${s##*:}
    $LMP -var vel 0.10 -var nsteps 200000 -var ave_n 100 -var stag $stag -var vtag $vtag \
         -in in.cu_pull_300K_dt0p5 -log log.pull300K_$vtag
  done
fi

# B. Barra L = 10 nm, 300 K, 10 m/s, dt = 0.5 fs, 3 sementes (~25 min cada)
if run B; then
  cd "$ROOT/04_lammps_bars"
  for s in "492845:" "918273:_s2" "135791:_s3"; do
    seed=${s%%:*}; suf=${s##*:}
    $LMP -var Lnm 10 -var vel 0.10 -var nsteps 360000 -var ave_n 100 -var seed $seed \
         -var tag L10nm_v10ms_dt0p5$suf -in in.bar_300K_pull_dt0p5 -log log.bar300K_L10nm_v10ms_dt0p5$suf
  done
fi

# C. Intervalo de snap-back do MD a 300 K: L = 2, 3, 4 nm a dt = 0.5 fs (L = 5 nm ja existe)
#    (~5-10 min cada; L = 3 e 4 nm precisam primeiro da relaxacao a 0 K, alguns segundos)
if run C; then
  cd "$ROOT/04_lammps_bars"
  for L in 3 4; do
    [[ -f data.bar_L${L}nm_0K_eq ]] || $LMP -var Lnm $L -in in.bar_0K_relax -log log.bar0K_relax_L${L}nm
  done
  for Ln in "2:160000" "3:180000" "4:200000"; do
    L=${Ln%%:*}; n=${Ln##*:}
    $LMP -var Lnm $L -var vel 0.10 -var nsteps $n -var ave_n 100 -var seed 492845 \
         -var tag L${L}nm_v10ms_dt0p5 -in in.bar_300K_pull_dt0p5 -log log.bar300K_L${L}nm_v10ms_dt0p5
  done
fi

# D. Analise (Python 3) e regeneracao do registo de execucao
if run D; then
  cd "$ROOT"
  python3 05_python_bridge/run_python_timed.py \
      05_python_bridge/analyze_czm_300K_seeds.py \
      05_python_bridge/analyze_bars_300K_dt0p5.py \
      05_python_bridge/make_tabulated_law.py
  python3 05_python_bridge/make_execution_log.py
fi
