import csv, os
jobs = ["bar0K_L1p4nm_xn","bar0K_L1p5nm_xn","bar0K_L1p6nm_xn","bar0K_L2p6nm_bilin","bar0K_L2p7nm_bilin","bar0K_L2p8nm_bilin","bar0K_L5nm_xn_nlgeom","bar0K_L20nm_xn_nlgeom"]
for jn in jobs:
    fn = jn + "_curve.csv"
    if not os.path.exists(fn):
        print("MISSING:", fn); continue
    f = open(fn, "r"); rows = list(csv.reader(f))[1:]; f.close()
    u = [float(r[3]) for r in rows]; t = [float(r[6]) for r in rows]
    tpk = max(t); ip = t.index(tpk)
    recoil = u[ip] - min(u[ip:])
    du_step = min(u[k+1] - u[k] for k in range(ip, len(u)-1)) if ip < len(u)-1 else 0.0
    print("%-23s | n=%3d | t_pk=%.3f GPa | u_pk=%.4f nm | recoil=%.5f nm | min_du=%+.5f" % (jn, len(rows), tpk, u[ip], recoil, du_step))
print("sdeg_free_M3.json exists:", os.path.exists("sdeg_free_M3.json"), "size:", os.path.getsize("sdeg_free_M3.json") if os.path.exists("sdeg_free_M3.json") else 0)
