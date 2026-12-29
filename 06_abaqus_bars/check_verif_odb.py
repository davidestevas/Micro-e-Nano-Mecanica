from __future__ import print_function, division
import os
from odbAccess import openOdb

def get_nset(odb, name):
    if name in odb.rootAssembly.nodeSets:
        return odb.rootAssembly.nodeSets[name]
    for inst in odb.rootAssembly.instances.values():
        if name in inst.nodeSets:
            return inst.nodeSets[name]
    raise KeyError("NodeSet not found: " + name)

def get_energy_hist(step):
    for hr in step.historyRegions.values():
        if "ALLWK" in hr.historyOutputs:
            return hr.historyOutputs
    raise KeyError("ALLWK not found in historyRegions: " + str(step.historyRegions.keys()))

for name, expected_t0, expected_Gc in [
    ("verif_coh_bilin", 15.6991, 2.126821),
    ("verif_coh_xn",    15.6991, 2.126821),
]:
    if not os.path.exists(name + ".odb"):
        print("=== %s: .odb em falta (correr primeiro: abaqus python make_verif_inputs.py; abaqus job=%s) ===" % (name, name))
        continue
    odb = openOdb(name + ".odb", readOnly=True)
    step = odb.steps["PULL"]
    top_set = get_nset(odb, "TOP")
    us, ts = [], []
    for fr in step.frames:
        u3 = fr.fieldOutputs["U"].getSubset(region=top_set).values[0].data[2]
        rf3 = sum(v.data[2] for v in fr.fieldOutputs["RF"].getSubset(region=top_set).values)
        us.append(u3)
        ts.append(rf3)
    G_int = sum(0.5 * (ts[i] + ts[i + 1]) * (us[i + 1] - us[i]) for i in range(len(us) - 1))
    hist = get_energy_hist(step)
    allwk = hist["ALLWK"].data[-1][1]
    alldmd = hist["ALLDMD"].data[-1][1]
    allse = hist["ALLSE"].data[-1][1]
    allvd = hist["ALLVD"].data[-1][1]
    odb.close()
    t_pk = max(ts)
    u_pk = us[ts.index(t_pk)]
    print("=== VERIFICACAO: %s ===" % name)
    print("  Pico T_n  = %.4f GPa (alvo %.4f GPa, erro = %+.3f%%) em delta = %.4f nm" % (t_pk, expected_t0, 100.0 * (t_pk / expected_t0 - 1.0), u_pk))
    print("  Int T du  = %.5f J/m^2 (alvo %.5f J/m^2, erro = %+.3f%%)" % (G_int, expected_Gc, 100.0 * (G_int / expected_Gc - 1.0)))
    print("  Energias  : ALLWK=%.5f | ALLDMD=%.5f | ALLSE=%.5f | ALLVD=%.5f\n" % (allwk, alldmd, allse, allvd))

# --- C3D8 rodado para [310]: deformacao uniaxial eps33 = 1e-3 (topo e base sem deslocamento lateral)
# Resposta esperada: sigma33 / eps33 = C'_3333 = 188.84 GPa (Tabela 3.1; com sigma_xz livre seria M = 177.73 GPa)
C3333_ref = 188.84
if not os.path.exists("verif_c3d8_ortho.odb"):
    print("=== verif_c3d8_ortho: .odb em falta ===")
else:
    odb = openOdb("verif_c3d8_ortho.odb", readOnly=True)
    fr = odb.steps["UNIAX_STRAIN"].frames[-1]
    # S sai no referencial local do *ORIENTATION; a reacao RF3 no topo (area 1 nm^2) esta no global
    top = get_nset(odb, "TOP")
    rf3 = sum(v.data[2] for v in fr.fieldOutputs["RF"].getSubset(region=top).values)
    odb.close()
    C_fe = (rf3 / 1.0) / 1.0e-3
    print("=== VERIFICACAO: verif_c3d8_ortho ===")
    print("  sigma33/eps33 = %.3f GPa (alvo C'_3333 = %.2f GPa, erro = %+.3f%%)" % (C_fe, C3333_ref, 100.0 * (C_fe / C3333_ref - 1.0)))
