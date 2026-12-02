import os, json, csv
from odbAccess import openOdb

jobs = ["bar0K_L1p4nm_xn","bar0K_L1p5nm_xn","bar0K_L1p6nm_xn","bar0K_L2p6nm_bilin","bar0K_L2p7nm_bilin","bar0K_L2p8nm_bilin","bar0K_L5nm_xn_nlgeom","bar0K_L20nm_xn_nlgeom"]
for jn in jobs:
    if not os.path.exists(jn + ".odb"):
        print("MISSING:", jn); continue
    odb = openOdb(jn + ".odb", readOnly=True)
    ra = odb.rootAssembly
    inst = ra.instances[ra.instances.keys()[0]]
    rp = ra.nodeSets["RP"] if "RP" in ra.nodeSets.keys() else inst.nodeSets["RP"]
    bot = ra.nodeSets["BOT"] if "BOT" in ra.nodeSets.keys() else inst.nodeSets["BOT"]
    xs = [n.coordinates[0] for n in inst.nodes]
    ys = [n.coordinates[1] for n in inst.nodes]
    area = (max(xs) - min(xs)) * (max(ys) - min(ys))
    rows = []
    for k, fr in enumerate(odb.steps["PULL"].frames):
        u = float(fr.fieldOutputs["U"].getSubset(region=rp).values[0].data[2])
        rf_bot = -sum(float(v.data[2]) for v in fr.fieldOutputs["RF"].getSubset(region=bot).values)
        rows.append([k, float(fr.frameValue), u, u, rf_bot, area, rf_bot / area])
    odb.close()
    f = open(jn + "_curve.csv", "wb")
    wr = csv.writer(f); wr.writerow(["frame","lpf","u_raw","u_nm","rf_nN","area_nm2","tn_GPa"]); wr.writerows(rows); f.close()
    tpk = max(r[6] for r in rows); ip = [r[6] for r in rows].index(tpk)
    du_post = min(r[3] for r in rows[ip:]) - rows[ip][3]
    print("%-23s | t_pk=%.3f GPa | u_pk=%.4f nm | recoil=%.4f nm | nfr=%d" % (jn, tpk, rows[ip][3], -du_post, len(rows)))

odb = openOdb("gci_free_r2_M3.odb", readOnly=True)
ra = odb.rootAssembly
inst = ra.instances[ra.instances.keys()[0]]
frames = odb.steps["PULL"].frames
best_fr, best_diff = frames[-1], 999.0
for fr in frames:
    if "SDEG" in fr.fieldOutputs.keys():
        vals = [float(v.data) for v in fr.fieldOutputs["SDEG"].values]
        if vals:
            mv = sum(vals) / len(vals)
            if abs(mv - 0.55) < best_diff:
                best_diff = abs(mv - 0.55); best_fr = fr
nodes = {n.label: [float(c) for c in n.coordinates] for n in inst.nodes}
um = {v.nodeLabel: [float(c) for c in v.data] for v in best_fr.fieldOutputs["U"].values}
sdeg_el = {}
for v in best_fr.fieldOutputs["SDEG"].values:
    sdeg_el.setdefault(v.elementLabel, []).append(float(v.data))
coh = []
for el in inst.elements:
    if el.label in sdeg_el:
        pts = [[nodes[nl][i] + um[nl][i] for i in range(3)] for nl in el.connectivity]
        coh.append({"id": el.label, "pts": pts, "sdeg": sum(sdeg_el[el.label])/len(sdeg_el[el.label])})
box_def = [[min(nodes[nl][i]+um[nl][i] for nl in nodes), max(nodes[nl][i]+um[nl][i] for nl in nodes)] for i in range(3)]
f = open("sdeg_free_M3.json", "w")
json.dump({"frame": best_fr.frameId, "coh": coh, "n_nodes": len(nodes), "box_def": box_def}, f)
f.close(); odb.close()
print("OK: sdeg_free_M3.json guardado (%d el coesivos, frame %d)." % (len(coh), best_fr.frameId))
