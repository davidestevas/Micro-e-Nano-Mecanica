import os, re, glob, csv

rows = []
for dat in sorted(glob.glob("*.dat")):
    f = open(dat, "r"); txt = f.read(); f.close()
    w = re.findall(r"WALLCLOCK TIME\s*\(SEC\)\s*=\s*([0-9.]+)", txt)
    c = re.findall(r"TOTAL CPU TIME\s*\(SEC\)\s*=\s*([0-9.]+)", txt)
    job = os.path.splitext(os.path.basename(dat))[0]
    rows.append([job, float(w[-1]) if w else -1.0, float(c[-1]) if c else -1.0])

f = open("abaqus_timings.csv", "wb")
wr = csv.writer(f); wr.writerow(["job", "wallclock_s", "cpu_s"]); wr.writerows(rows); f.close()
sw = sum(r[1] for r in rows if r[1] > 0)
sc = sum(r[2] for r in rows if r[2] > 0)
print("OK timings: %d jobs | sum wallclock = %.1f s (%.2f min) | sum CPU = %.1f s" % (len(rows), sw, sw/60.0, sc))
