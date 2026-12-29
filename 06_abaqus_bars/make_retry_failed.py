# -*- coding: utf-8 -*-
"""Repete os 2 jobs que nao terminaram em run_novas_abaqus.ps1, com Riks mais fino.

  bar300Kmean_L20nm_xn -> bar300Kmean_L20nm_xn_r2 (arco max 0.012 -> 0.006, INC 320 -> 800)
  bar0K_L40nm_tab      -> bar0K_L40nm_tab_r2      (arco max 0.010 -> 0.005, INC 350 -> 900)
  bar0K_L10nm_tab      -> bar0K_L10nm_tab_r2      (ramo pos-pico com G_dmd errado; arco max 0.015 -> 0.005)

Os jobs originais (e o seu .msg/.sta) ficam intactos para diagnostico.
Executar em 06_abaqus_bars/:  abaqus python make_retry_failed.py
"""
from __future__ import print_function, division
import json
import make_bar_inp as mb

f = open("../05_python_bridge/czm_300K_seeds_summary.json", "r")
cal = json.load(f)["fe_calibration"]
f.close()
p300 = {"Lx": 1.148498, "Ly": 1.452747, "C11": 163.89, "C12": 120.15, "C44": 71.68,
        "t0": cal["t0_GPa"], "Gc": cal["Gc_Jm2"], "Kn_bil": cal["Kn_bil_GPa_per_nm"],
        "label": "300K-mean-%s" % cal["source_group"]}

mb.write_bar_inp("bar300Kmean_L20nm_xn_r2", 20.0, law="xn", params=p300, riks_inc=800, arc_max=0.006)
mb.write_bar_inp("bar0K_L40nm_tab_r2", 40.0, law="tab", temp_K=0, riks_inc=900, arc_max=0.005)
# bar0K_L10nm_tab terminou, mas o ramo pos-pico nao e fisico (G_dmd = 4.70 J/m^2 contra 2.127): Riks mais fino
mb.write_bar_inp("bar0K_L10nm_tab_r2", 10.0, law="tab", temp_K=0, riks_inc=900, arc_max=0.005)

f = open("jobs_retry.txt", "w")
f.write("bar300Kmean_L20nm_xn_r2\nbar0K_L40nm_tab_r2\nbar0K_L10nm_tab_r2\n")
f.close()
print("OK: 3 .inp gerados; lista em jobs_retry.txt")
