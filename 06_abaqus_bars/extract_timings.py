import os, re, glob, csv, sys

# Uso: abaqus python extract_timings.py [ficheiro_saida.csv]
# Le o JOB TIME SUMMARY de TODOS os .msg da pasta (jobs base, GCI, verificacao e novos).
# Por omissao escreve abaqus_timings_new.csv (comportamento original);
# use "abaqus_timings_all.csv" para a tabela completa lida por make_execution_log.py.
out_csv = sys.argv[1] if len(sys.argv) > 1 else "abaqus_timings_new.csv"

num = r"([0-9]+(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)"
rows = []
for msg in sorted(glob.glob("*.msg")):
    txt = open(msg, "r").read()
    if "JOB TIME SUMMARY" not in txt:
        continue
    blk = txt.split("JOB TIME SUMMARY")[-1]
    w = re.search(r"WALLCLOCK TIME\s*\(SEC\)\s*=\s*" + num, blk)
    c = re.search(r"TOTAL CPU TIME\s*\(SEC\)\s*=\s*" + num, blk)
    if w and c:
        job = os.path.splitext(os.path.basename(msg))[0]
        rows.append([job, float(w.group(1)), float(c.group(1))])

f = open(out_csv, "wb")
wr = csv.writer(f); wr.writerow(["job", "wallclock_s", "cpu_s"]); wr.writerows(rows); f.close()
sw = sum(r[1] for r in rows); sc = sum(r[2] for r in rows)
for r in rows:
    print("  %-24s | wall=%6.1f s | cpu=%6.1f s" % (r[0], r[1], r[2]))
print("TOTAL (%d completed standard.exe jobs): wall=%.1f s (%.2f min) | cpu=%.1f s (%.2f min)" % (len(rows), sw, sw/60.0, sc, sc/60.0))
