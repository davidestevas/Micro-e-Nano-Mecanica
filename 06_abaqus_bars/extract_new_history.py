import os, re, csv
from odbAccess import openOdb

jobs = ["bar0K_L1p4nm_xn","bar0K_L1p5nm_xn","bar0K_L1p6nm_xn","bar0K_L2p6nm_bilin","bar0K_L2p7nm_bilin","bar0K_L2p8nm_bilin","bar0K_L5nm_xn_nlgeom","bar0K_L20nm_xn_nlgeom"]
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
    m = re.search(r"\*CLOAD\s*\n\s*[^,]+,\s*3,\s*([0-9.eE+-]+)", txt)
    fref = float(m.group(1)) if m else 1.0
    hregs = odb.steps["PULL"].historyRegions
    u_hist, lpf_hist, u_key = None, None, ""
    for k in hregs.keys():
        ho = hregs[k].historyOutputs
        if "LPF" in ho.keys():
            lpf_hist = ho["LPF"].data
        if "U3" in ho.keys() and k.endswith(".%d" % rp_label):
            u_hist = ho["U3"].data; u_key = k
    if u_hist is None:
        # fallback: escolher a regiao U3 com maior deslocamento maximo (topo)
        best_max = -1.0
        for k in hregs.keys():
            ho = hregs[k].historyOutputs
            if "U3" in ho.keys():
                mx = max(float(v[1]) for v in ho["U3"].data)
                if mx > best_max:
                    best_max = mx; u_hist = ho["U3"].data; u_key = k
    n = min(len(u_hist), len(lpf_hist))
    rows = []
    for i in range(n):
        lpf = float(lpf_hist[i][1]); u = float(u_hist[i][1]); rf = lpf * fref
        rows.append([i, lpf, u, u, rf, area, rf / area])
    odb.close()
    f = open(jn + "_curve.csv", "wb")
    wr = csv.writer(f); wr.writerow(["frame","lpf","u_raw","u_nm","rf_nN","area_nm2","tn_GPa"]); wr.writerows(rows); f.close()
    tpk = max(r[6] for r in rows); ip = [r[6] for r in rows].index(tpk)
    du_post = [rows[i+1][3] - rows[i][3] for i in range(ip, len(rows)-1)]
    min_du = min(du_post) if du_post else 0.0
    recoil = max(0.0, rows[ip][3] - min(r[3] for r in rows[ip:]))
    snap = "SNAP-BACK" if min_du < -1e-6 else "STABLE   "
    print("%-22s | %s | t_pk=%.3f GPa | u_pk=%.4f nm | recoil=%.5f nm | min_du=%+.5f (%s)" % (jn, snap, tpk, rows[ip][3], recoil, min_du, u_key))
