# -*- coding: utf-8 -*-
"""Gera os .inp novos do Abaqus (executar em 06_abaqus_bars/ com: abaqus python make_300K_mean_and_tab.py).

1) 300 K, 10 m/s, lei calibrada pela MEDIA das 3 sementes (e nao pela semente 1):
   le ../05_python_bridge/czm_300K_seeds_summary.json -> "fe_calibration"
   (grupo dt = 0.5 fs se ja existir, senao dt = 1.0 fs; ver analyze_czm_300K_seeds.py).
   Jobs: bar300Kmean_L{2,3,5,10,20,40}nm_xn, bar300Kmean_L{2,3,5,10,20}nm_bilin
         e intervalos de snap-back em passos de 0.1 nm em torno das previsoes analiticas.

2) 0 K, lei TABELADA a partir da curva MD (czm_tab_0K.json, de make_tabulated_law.py):
   Jobs: bar0K_L{2,5,10,20,40}nm_tab e intervalo de snap-back em torno de M0/Ks,max (~1.12 nm).

Compativel com Python 2.7 (abaqus python) e Python 3.
"""
from __future__ import print_function, division
import json
import math
import make_bar_inp as mb

# Geometria e constantes elasticas a 300 K (iguais ao ramo temp_K=30010 de make_bar_inp.py)
LX300, LY300 = 1.148498, 1.452747
C300 = (163.89, 120.15, 71.68)

f = open("../05_python_bridge/czm_300K_seeds_summary.json", "r")
cal = json.load(f)["fe_calibration"]
f.close()

p300 = {"Lx": LX300, "Ly": LY300, "C11": C300[0], "C12": C300[1], "C44": C300[2],
        "t0": cal["t0_GPa"], "Gc": cal["Gc_Jm2"], "Kn_bil": cal["Kn_bil_GPa_per_nm"],
        "label": "300K-mean-%s" % cal["source_group"]}
print("300 K (media, grupo %s): t0 = %.4f GPa | Gc = %.4f J/m^2 | Kn_bil = %.2f GPa/nm"
      % (cal["source_group"], p300["t0"], p300["Gc"], p300["Kn_bil"]))


def tag(L):
    s = ("%.1f" % L).replace(".", "p")
    return s[:-2] if s.endswith("p0") else s


jobs = []

# --- 1. 300 K com a media das sementes -------------------------------------------------
for L in [2.0, 3.0, 5.0, 10.0, 20.0, 40.0]:
    amax = 0.012 if L >= 20.0 else 0.020
    jn = "bar300Kmean_L%snm_xn" % tag(L)
    mb.write_bar_inp(jn, L, law="xn", params=p300, riks_inc=320, arc_max=amax)
    jobs.append(jn)
for L in [2.0, 3.0, 5.0, 10.0, 20.0]:
    jn = "bar300Kmean_L%snm_bilin" % tag(L)
    mb.write_bar_inp(jn, L, law="bilin", params=p300, riks_inc=350, arc_max=0.015, frac_fillet=0.15)
    jobs.append(jn)

Lxn = cal["L_snap_xn_PBC_nm"]
fx = math.floor(Lxn * 10.0) / 10.0
for L in [fx, fx + 0.1, fx + 0.2]:
    jn = "bar300Kmean_L%snm_xn" % tag(L)
    if jn not in jobs:
        mb.write_bar_inp(jn, L, law="xn", params=p300, h_fine=0.20, z_fine=1.2, riks_inc=300, arc_max=0.012)
        jobs.append(jn)
Lbil = cal["L_snap_bil_sharp_PBC_nm"]
fb = math.floor(Lbil * 10.0) / 10.0
for L in [fb - 0.1, fb, fb + 0.1]:
    jn = "bar300Kmean_L%snm_bilin" % tag(L)
    if jn not in jobs:
        mb.write_bar_inp(jn, L, law="bilin", params=p300, h_fine=0.20, z_fine=2.0, riks_inc=300, arc_max=0.012, frac_fillet=0.15)
        jobs.append(jn)
print("Previsoes 300 K (media): L_snap XN = %.3f nm | Bilinear (canto vivo) = %.3f nm" % (Lxn, Lbil))

# --- 2. 0 K com a lei tabelada do MD ----------------------------------------------------
f = open("czm_tab_0K.json", "r")
tab = json.load(f)
f.close()
for L in [2.0, 5.0, 10.0, 20.0, 40.0]:
    amax = 0.010 if L >= 20.0 else 0.015
    jn = "bar0K_L%snm_tab" % tag(L)
    mb.write_bar_inp(jn, L, law="tab", temp_K=0, riks_inc=350, arc_max=amax)
    jobs.append(jn)
Ltab = tab["L_snap_tab_PBC_nm"]
ft = math.floor(Ltab * 10.0) / 10.0
for L in [ft - 0.1, ft, ft + 0.1]:
    jn = "bar0K_L%snm_tab" % tag(L)
    if jn not in jobs:
        mb.write_bar_inp(jn, L, law="tab", temp_K=0, h_fine=0.20, z_fine=1.0, riks_inc=300, arc_max=0.012)
        jobs.append(jn)
print("Previsao 0 K (lei tabelada): L_snap = M0/Ks,max = %.3f nm" % Ltab)

f = open("jobs_300K_mean_and_tab.txt", "w")
f.write("\n".join(jobs) + "\n")
f.close()
print("OK: %d .inp gerados; lista em jobs_300K_mean_and_tab.txt" % len(jobs))
