# Completa run_novas_abaqus.ps1 SEM repetir os 23 jobs que ja terminaram.
# Executar em PowerShell dentro de 06_abaqus_bars/ do clone onde estao os .odb (C:\temp\MNM_correcoes).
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

# 0. Diagnostico dos 2 jobs que falharam: erros do .msg e fim do .sta (guardado em falhas_diagnostico.txt)
"" | Out-File -Encoding ascii falhas_diagnostico.txt
foreach ($j in @("bar300Kmean_L20nm_xn", "bar0K_L40nm_tab")) {
    "===== $j =====" | Out-File -Append -Encoding ascii falhas_diagnostico.txt
    if (Test-Path "$j.msg") { Select-String -Path "$j.msg" -Pattern "ERROR" -Context 0,4 | Select-Object -Last 5 | Out-String | Out-File -Append -Encoding ascii falhas_diagnostico.txt }
    if (Test-Path "$j.sta") { Get-Content "$j.sta" -Tail 15 | Out-File -Append -Encoding ascii falhas_diagnostico.txt }
}
Get-Content falhas_diagnostico.txt

# 1. Repetir os 2 jobs com Riks mais fino (nomes *_r2; os originais ficam)
abaqus python make_retry_failed.py
foreach ($j in @("bar300Kmean_L20nm_xn_r2", "bar0K_L40nm_tab_r2")) { Run-AbqTimed $j }

# 2. Verificacao de um elemento (os .odb nao existiam neste clone)
abaqus python make_verif_inputs.py
foreach ($v in @("verif_c3d8_ortho", "verif_coh_bilin", "verif_coh_xn")) { Run-AbqTimed $v }
abaqus python check_verif_odb.py | Tee-Object -FilePath verif_summary.txt

# 3. Curvas e tabela resumo de TODOS os jobs novos (25 + 2 repeticoes)
Get-Content jobs_300K_mean_and_tab.txt, jobs_retry.txt | Out-File -Encoding ascii jobs_novos_todos.txt
abaqus python extract_bar_odb.py OUT:abaqus_summary_new.csv LIST:jobs_novos_todos.txt

# 4. Tempos reais de todos os .msg, com o estado lido do .sta
abaqus python extract_timings.py abaqus_timings_all.csv
