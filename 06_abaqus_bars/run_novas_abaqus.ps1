# Novas corridas Abaqus do Projeto C1 (executar em PowerShell dentro de 06_abaqus_bars/).
# Pre-requisitos (Maquina A, na raiz do repositorio):
#   python3 05_python_bridge/analyze_czm_300K_seeds.py   -> czm_300K_seeds_summary.json
#   python3 05_python_bridge/make_tabulated_law.py       -> 06_abaqus_bars/czm_tab_0K.json
$ErrorActionPreference = "Continue"
$timingCsv = "abaqus_wallclock_ps.csv"
if (-not (Test-Path $timingCsv)) { "job,status,wallclock_s,machine" | Out-File -Encoding ascii $timingCsv }

function Run-AbqTimed($job) {
    $t = Measure-Command { abaqus job=$job interactive ask_delete=OFF | Out-Host }
    $ok = (Test-Path "$job.sta") -and ((Get-Content "$job.sta" -Tail 5 | Out-String) -match "COMPLETED SUCCESSFULLY")
    $st = if ($ok) { "COMPLETED" } else { "INCOMPLETE" }
    "$job,$st,$([math]::Round($t.TotalSeconds,1)),$env:COMPUTERNAME" | Out-File -Append -Encoding ascii $timingCsv
    Write-Host ">>> $job : $st em $([math]::Round($t.TotalSeconds,1)) s" -ForegroundColor Cyan
}

# 1. Gerar os .inp (300 K com a media das 3 sementes + 0 K com a lei tabelada do MD)
abaqus python make_300K_mean_and_tab.py
$jobs = Get-Content jobs_300K_mean_and_tab.txt | Where-Object { $_.Trim() -ne "" }
foreach ($j in $jobs) { Run-AbqTimed $j }

# 2. Curvas e tabela resumo dos jobs novos (nao reescreve abaqus_summary.csv)
abaqus python extract_bar_odb.py --out=abaqus_summary_new.csv --list=jobs_300K_mean_and_tab.txt

# 3. Verificacao de um elemento (o relatorio cita estes numeros): guardar a saida em texto
abaqus python check_verif_odb.py | Tee-Object -FilePath verif_summary.txt

# 4. Tempos reais (JOB TIME SUMMARY) de TODOS os .msg presentes na pasta
#    Se os .msg dos 39 jobs base ja nao existirem, correr antes .\run_all_abaqus.ps1 (cada job < 2 min).
abaqus python extract_timings.py abaqus_timings_all.csv
