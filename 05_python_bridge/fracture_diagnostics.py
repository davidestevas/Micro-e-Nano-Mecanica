import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

def read_lammpstrj(path):
    frames, lines, i = [], Path(path).read_text().splitlines(), 0
    while i < len(lines):
        if lines[i].startswith("ITEM: TIMESTEP"):
            ts = int(lines[i+1]); n = int(lines[i+3])
            bx = [list(map(float, lines[i+5+k].split()[:2])) for k in range(3)]
            arr = np.loadtxt(lines[i+9:i+9+n])
            frames.append({"ts": ts, "box": np.array(bx), "data": arr})
            i += 9 + n
        else:
            i += 1
    return frames

def write_ovito_frame(path, box, xyz, types):
    lines = ["ITEM: TIMESTEP\n0\n", f"ITEM: NUMBER OF ATOMS\n{len(xyz)}\n",
             "ITEM: BOX BOUNDS pp pp ss\n",
             f"{box[0,0]:.6f} {box[0,1]:.6f}\n", f"{box[1,0]:.6f} {box[1,1]:.6f}\n", f"{box[2,0]:.6f} {box[2,1]:.6f}\n",
             "ITEM: ATOMS id type x y z\n"]
    for i, (r, t) in enumerate(zip(xyz, types), 1):
        lines.append(f"{i} {int(t)} {r[0]:.6f} {r[1]:.6f} {r[2]:.6f}\n")
    Path(path).write_text("".join(lines))

def split_diag(f0, f1):
    p0 = f0["data"][np.argsort(f0["data"][:, 0].astype(int))]
    p1 = f1["data"][np.argsort(f1["data"][:, 0].astype(int))]
    g1_0 = p0[:, 4] < 0.0
    zs = np.sort(p1[:, 4])
    ig = int(np.argmax(np.diff(zs)))
    zcut = 0.5 * (zs[ig] + zs[ig+1])
    bot1 = p1[:, 4] < zcut
    Lxy = f1["box"][:2, 1] - f1["box"][:2, 0]
    A, B = p1[bot1, 2:5], p1[~bot1, 2:5]
    dxyz = A[:, None, :] - B[None, :, :]
    dxyz[:, :, 0] -= Lxy[0] * np.round(dxyz[:, :, 0] / Lxy[0])
    dxyz[:, :, 1] -= Lxy[1] * np.round(dxyz[:, :, 1] / Lxy[1])
    dmin = float(np.sqrt(np.sum(dxyz**2, axis=2)).min())
    return {"z_gap_A": float(zs[ig+1]-zs[ig]), "dmin_3D_A": dmin,
            "g1_to_top": int(np.sum(g1_0 & (~bot1))), "g2_to_bot": int(np.sum((~g1_0) & bot1)),
            "zcut": float(zcut), "g1_0": g1_0, "p1": p1}

out = {}
ov = ROOT / "08_report/ovito_frames"; ov.mkdir(parents=True, exist_ok=True)

print("\n=== 0 K BARS (COM *_cont PARA L=20, 40 nm) ===")
for L in [2, 5, 10, 20, 40]:
    f0 = read_lammpstrj(ROOT / f"04_lammps_bars/dump.bar0K_L{L}nm.lammpstrj")[0]
    p_end = ROOT / (f"04_lammps_bars/dump.bar0K_L{L}nm_cont.lammpstrj" if L >= 20 else f"04_lammps_bars/dump.bar0K_L{L}nm.lammpstrj")
    f1 = read_lammpstrj(p_end)[-1]
    r = split_diag(f0, f1)
    out[f"bar0K_L{L}nm"] = {k: r[k] for k in ("z_gap_A", "dmin_3D_A", "g1_to_top", "g2_to_bot")}
    print(f"  L={L:2d} nm: g1->top={r['g1_to_top']}, g2->bot={r['g2_to_bot']}, dmin_3D={r['dmin_3D_A']:.2f} A")
    if L == 5:
        p0 = f0["data"][np.argsort(f0["data"][:, 0].astype(int))]
        m0 = np.abs(p0[:, 4]) <= 14.0
        write_ovito_frame(ov / "panel_a_kite_units.lammpstrj", f0["box"], p0[m0, 2:5], np.where(p0[m0, 4] < 0, 1, 2))
        m1 = np.abs(r["p1"][:, 4] - r["zcut"]) <= 18.0
        write_ovito_frame(ov / "panel_b_step_4atoms.lammpstrj", f1["box"], r["p1"][m1, 2:5], np.where(r["g1_0"][m1], 1, 2))

print("\n=== 300 K CZM PULLS ===")
for tag in ["v10ms", "v1ms", "v10ms_s2", "v10ms_s3"]:
    p = ROOT / f"03_lammps_czm_pull/dump.pull300K_{tag}.lammpstrj"
    if p.exists():
        fs = read_lammpstrj(p)
        r = split_diag(fs[0], fs[-1])
        out[f"czm300K_{tag}"] = {k: r[k] for k in ("z_gap_A", "dmin_3D_A", "g1_to_top", "g2_to_bot")}
        print(f"  {tag:<9s}: g1->top={r['g1_to_top']:2d}, g2->bot={r['g2_to_bot']:2d}, dmin_3D={r['dmin_3D_A']:.2f} A")
        if tag == "v10ms":
            fi = fs[int(0.45 * len(fs))]
            p0 = fs[0]["data"][np.argsort(fs[0]["data"][:, 0].astype(int))]
            pi = fi["data"][np.argsort(fi["data"][:, 0].astype(int))]
            mi = np.abs(pi[:, 4]) <= 16.0
            write_ovito_frame(ov / "panel_c_bridges_300K.lammpstrj", fi["box"], pi[mi, 2:5], np.where(p0[mi, 4] < 0, 1, 2))

fs4 = read_lammpstrj(ROOT / "04_lammps_bars/dump.bar300K_L5nm_v10ms_4x4.lammpstrj")
p0_4 = fs4[0]["data"][np.argsort(fs4[0]["data"][:, 0].astype(int))]
# pick frame right at crack nucleation (around u ~ 0.60 nm, i.e., ~50% of 1.2 nm)
fi4 = fs4[int(0.50 * len(fs4))]
pi4 = fi4["data"][np.argsort(fi4["data"][:, 0].astype(int))]
m4 = np.abs(pi4[:, 4] - np.median(pi4[:, 4])) <= 18.0
write_ovito_frame(ov / "panel_d_nucleation_4x4.lammpstrj", fi4["box"], pi4[m4, 2:5], np.where(p0_4[m4, 4] < 0, 1, 2))
print(f"\nOK: 4 ficheiros OVITO criados em 08_report/ovito_frames/ (4x4 frame ts={fi4['ts']}/{fs4[-1]['ts']})")
(ROOT / "05_python_bridge/fracture_diagnostics_summary.json").write_text(json.dumps(out, indent=2))
