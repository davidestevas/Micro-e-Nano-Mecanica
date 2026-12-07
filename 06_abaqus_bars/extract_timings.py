import os, re, glob, csv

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

f = open("abaqus_timings_new.csv", "wb")
wr = csv.writer(f); wr.writerow(["job", "wallclock_s", "cpu_s"]); wr.writerows(rows); f.close()
sw = sum(r[1] for r in rows); sc = sum(r[2] for r in rows)
for r in rows:
    print("  %-24s | wall=%6.1f s | cpu=%6.1f s" % (r[0], r[1], r[2]))
print("TOTAL (%d completed standard.exe jobs): wall=%.1f s (%.2f min) | cpu=%.1f s (%.2f min)" % (len(rows), sw, sw/60.0, sc, sc/60.0))
