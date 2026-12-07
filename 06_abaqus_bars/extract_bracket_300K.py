import re, csv
from odbAccess import openOdb

jobs = ["bar300K_L2p1nm_xn","bar300K_L2p2nm_xn","bar300K_L2p3nm_xn","bar300K_L3p7nm_bilin","bar300K_L3p8nm_bilin","bar300K_L3p9nm_bilin"]
for jn in jobs:
    odb = openOdb(jn + ".odb", readOnly=True)
    ra = odb.rootAssembly
    inst = ra.instances[ra.instances.keys()[0]]
    xs = [n.coordinates[0] for n in inst.nodes]
    ys = [n.coordinates[1] for n in inst.nodes]
    area = (max(xs) - min(xs)) * (max(ys) - min(ys))
    rp = ra.nodeSets["RP"] if "RP" in ra.nodeSets.keys() else inst.nodeSets["RP"]
    rp_nodes = rp.nodes[0] if isinstance(rp.nodes[0], (tuple, list)) else rp.nodes
    rp_label = rp_nodes[0].label
    txt = open(jn + ".inp").read()
    fref = float(re.search(r"\*CLOAD\s*\n\s*[^,]+,\s*3,\s*([0-9.eE+-]+)", txt).group(1))
    hregs = odb.steps["PULL"].historyRegions
    u_hist, lpf_hist = None, None
    for k in hregs.keys():
        ho = hregs[k].historyOutputs
        if "LPF" in ho.keys(): lpf_hist = ho["LPF"].data
        if "U3" in ho.keys() and k.endswith(".%d" % rp_label): u_hist = ho["U3"].data
    n = min(len(u_hist), len(lpf_hist))
    rows = [[i, float(lpf_hist[i][1]), float(u_hist[i][1]), float(u_hist[i][1]), float(lpf_hist[i][1])*fref, area, float(lpf_hist[i][1])*fref/area] for i in range(n)]
    odb.close()
    f = open(jn + "_curve.csv", "wb")
    wr = csv.writer(f); wr.writerow(["frame","lpf","u_raw","u_nm","rf_nN","area_nm2","tn_GPa"]); wr.writerows(rows); f.close()
    tpk = max(r[6] for r in rows); ip = [r[6] for r in rows].index(tpk)
    min_du = min(rows[i+1][3] - rows[i][3] for i in range(ip, len(rows)-1))
    recoil = max(0.0, rows[ip][3] - min(r[3] for r in rows[ip:]))
    snap = "SNAP-BACK" if min_du < -1e-6 else "STABLE   "
    print("%-22s | %s | t_pk=%.3f GPa | u_pk=%.4f nm | recoil=%.5f nm | min_du=%+.5f" % (jn, snap, tpk, rows[ip][3], recoil, min_du))

print("\n=== DIAGNOSTICO TEMPOS (.dat e .msg) ===")
for fn in ["bar0K_L20nm_xn_nlgeom.dat", "gci_free_r2_M3.dat", "bar0K_L20nm_xn_nlgeom.msg", "gci_free_r2_M3.msg"]:
    try:
        lines = [l.strip() for l in open(fn) if "TIME" in l.upper()]
        print("---", fn, "---")
        for l in lines[-6:]: print(" ", l)
    except IOError:
        print("---", fn, "NAO EXISTE ---")
