# Corrige a extracao dos jobs novos (F_ref lido do .inp; snap-back por du < 0) e repete so bar0K_L10nm_tab.
# Executar em PowerShell dentro de 06_abaqus_bars/ (C:\temp\MNM_correcoes). Nao repete nenhum outro job.
$ErrorActionPreference = "Continue"
$timingCsv = "abaqus_wallclock_ps.csv"
function Run-AbqTimed($job) {
    $t = Measure-Command { abaqus job=$job interactive ask_delete=OFF | Out-Host }
    $ok = (Test-Path "$job.sta") -and ((Get-Content "$job.sta" -Tail 5 | Out-String) -match "COMPLETED SUCCESSFULLY")
    $st = if ($ok) { "COMPLETED" } else { "INCOMPLETE" }
    "$job,$st,$([math]::Round($t.TotalSeconds,1)),$env:COMPUTERNAME" | Out-File -Append -Encoding ascii $timingCsv
    Write-Host ">>> $job : $st em $([math]::Round($t.TotalSeconds,1)) s" -ForegroundColor Cyan
}

# 1. Gerar e correr so bar0K_L10nm_tab_r2 (os outros dois *_r2 ja existem e nao sao repetidos)
abaqus python make_retry_failed.py
Run-AbqTimed "bar0K_L10nm_tab_r2"

# 2. Reextrair as curvas de todos os jobs novos com o extract_bar_odb.py corrigido
Get-Content jobs_300K_mean_and_tab.txt, jobs_retry.txt | Out-File -Encoding ascii jobs_novos_todos.txt
abaqus python extract_bar_odb.py OUT:abaqus_summary_new.csv LIST:jobs_novos_todos.txt | Tee-Object -FilePath abaqus_summary_new.txt

# 3. Tempos de todos os .msg
abaqus python extract_timings.py abaqus_timings_all.csv
