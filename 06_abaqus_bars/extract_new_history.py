import os, re, csv
from odbAccess import openOdb

# Ler a logica de extract_bar_odb.py e aplicar aos 8 novos jobs (History Output completo)
jobs = ["bar0K_L1p4nm_xn","bar0K_L1p5nm_xn","bar0K_L1p6nm_xn","bar0K_L2p6nm_bilin","bar0K_L2p7nm_bilin","bar0K_L2p8nm_bilin","bar0K_L5nm_xn_nlgeom","bar0K_L20nm_xn_nlgeom"]
for jn in jobs:
    odb = openOdb(jn + ".odb", readOnly=True)
    ra = odb.rootAssembly
    inst = ra.instances[ra.instances.keys()[0]]
    xs = [n.coordinates[0] for n in inst.nodes]
    ys = [n.coordinates[1] for n in inst.nodes]
    area = (max(xs) - min(xs)) * (max(ys) - min(ys))
    # Ler F_ref do .inp (*CLOAD)
    txt = open(jn + ".inp").read()
    m = re.search(r"\*CLOAD\s*\n\s*[^,]+,\s*3,\s*([0-9.eE+-]+)", txt)
    fref = float(m.group(1)) if m else 1.0
    st = odb.steps["PULL"]
    hregs = st.historyRegions
    u_hist, lpf_hist = None, None
    for k in hregs.keys():
        ho = hregs[k].historyOutputs
        if "U3" in ho.keys() and ("RP" in k.upper() or u_hist is None):
            u_hist = ho["U3"].data
        if "LPF" in ho.keys():
            lpf_hist = ho["LPF"].data
    if u_hist is None or lpf_hist is None:
        print("KEYS", jn, [(k, hregs[k].historyOutputs.keys()) for k in hregs.keys()])
        odb.close(); continue
    n = min(len(u_hist), len(lpf_hist))
    rows = []
    for i in range(n):
        lpf = float(lpf_hist[i][1])
        u = float(u_hist[i][1])
        rf = lpf * fref
        rows.append([i, lpf, u, u, rf, area, rf / area])
    odb.close()
    f = open(jn + "_curve.csv", "wb")
    wr = csv.writer(f); wr.writerow(["frame","lpf","u_raw","u_nm","rf_nN","area_nm2","tn_GPa"]); wr.writerows(rows); f.close()
    tpk = max(r[6] for r in rows); ip = [r[6] for r in rows].index(tpk)
    recoil = rows[ip][3] - min(r[3] for r in rows[ip:])
    du_min = min(rows[i+1][3] - rows[i][3] for i in range(ip, len(rows)-1)) if ip < len(rows)-1 else 0.0
    print("%-23s | n=%3d | t_pk=%.3f GPa | u_pk=%.4f nm | recoil=%.5f nm | min_du=%+.5f" % (jn, n, tpk, rows[ip][3], recoil, du_min))
