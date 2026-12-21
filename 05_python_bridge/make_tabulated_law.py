"""Lei coesiva tabelada diretamente da curva atomistica a 0 K (Hmob11), para o Abaqus.

As leis bilinear e Xu-Needleman so igualam t0 e G_c; o pico (delta ~ 0.08 nm no MD contra
0.029 / 0.050 nm) e o declive maximo de amolecimento (que fixa L_snap) nao sao reproduzidos.
Esta lei usa a propria curva T_n(delta) do MD:

  1. delta = u - T_n L_mob / M0  (mesma definicao de analyze_czm_0K.py);
  2. reamostragem em NPTS pontos de delta uniformes ate T_n -> 0;
  3. rigidez inicial K_n = declive do troco T_n <= INIT_FRAC t0 (ajuste pela origem);
  4. inicio de dano em delta_i = t_i / K_n, com t_i = T_n(delta_i) (intersecao com a curva);
  5. dano D(delta) = 1 - T_n / (K_n delta), forcado a ser monotono crescente.

A tabela (D, delta - delta_i) entra em *DAMAGE EVOLUTION, TYPE=DISPLACEMENT, SOFTENING=TABULAR,
exatamente como para a lei Xu-Needleman em make_bar_inp.py.

Escreve 06_abaqus_bars/czm_tab_0K.json (unidades nm-GPa), lido por make_bar_inp.py (law="tab").
Uso (na raiz do repositorio):  python3 05_python_bridge/make_tabulated_law.py
"""
import json
import re
from pathlib import Path

import numpy as np

trapz = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

ROOT = Path(__file__).resolve().parents[1]
PULL = ROOT / "03_lammps_czm_pull/pull0K_Hmob11.dat"
OUT = ROOT / "06_abaqus_bars/czm_tab_0K.json"
NPTS = 160
INIT_FRAC = 0.10

M0 = json.loads((ROOT / "05_python_bridge/cu_elastic_summary.json").read_text())["T_0K"]["M_free_shear_310_GPa"]

hdr = PULL.read_text().splitlines()[0]
Lmob0 = float(re.search(r"Lmob0=([0-9.\-]+)", hdr).group(1))  # A
d = np.loadtxt(PULL, comments="#")
u, tn = d[:, 1], d[:, 2]
delta = (u - tn * Lmob0 / M0) * 0.1  # nm

# troco ate separacao completa (primeiro ponto apos o pico com T_n <= 0.5% t0)
ip = int(np.argmax(tn))
t0 = float(tn[ip])
end = ip + int(np.argmax(tn[ip:] <= 0.005 * t0))
dl, tl = delta[:end + 1], np.clip(tn[:end + 1], 0.0, None)
Gc_md = float(trapz(tn[:end + 1], dl))  # GPa*nm = J/m^2

# delta tem de ser crescente para reamostrar (MS abaixo de L_snap: e)
assert np.all(np.diff(dl) > 0), "delta nao monotono: escolher um pull abaixo de L_snap"
dg = np.linspace(0.0, dl[-1], NPTS + 1)
tg = np.interp(dg, dl, tl)

mask = (tl > 0) & (tl <= INIT_FRAC * t0) & (np.arange(len(tl)) <= ip)  # pontos MD brutos
Kn = float(np.sum(dl[mask] * tl[mask]) / np.sum(dl[mask] ** 2))  # GPa/nm, ajuste pela origem
# intersecao da reta K_n delta com a curva (primeiro ponto em que a curva fica abaixo da reta)
k = int(np.argmax(tg[1:] < Kn * dg[1:])) + 1
d_i = float(dg[k - 1] + (dg[k] - dg[k - 1]) * 0.5)
t_i = float(Kn * d_i)

rows = [(0.0, 0.0)]
Dprev = 0.0
for dd, tt in zip(dg[k:], tg[k:]):
    D = 1.0 - tt / (Kn * dd)
    D = min(max(D, Dprev + 1e-8), 0.9999)
    rows.append((D, dd - d_i))
    Dprev = D
rows[-1] = (0.9999, rows[-1][1])

# curva efetivamente vista pelo Abaqus e as suas grandezas
dd_tab = np.array([0.0, d_i] + [d_i + r[1] for r in rows[1:]])
tt_tab = np.array([0.0, t_i] + [(1.0 - r[0]) * Kn * (d_i + r[1]) for r in rows[1:]])
Gc_tab = float(trapz(tt_tab, dd_tab))
ipk = int(np.argmax(tt_tab))
slopes = -np.diff(tt_tab[ipk:]) / np.diff(dd_tab[ipk:])
Ks_max = float(np.max(slopes))

out = {
    "source": "03_lammps_czm_pull/pull0K_Hmob11.dat", "M0_GPa": M0, "Lmob0_nm": Lmob0 * 0.1,
    "t0_md_GPa": t0, "Gc_md_Jm2": Gc_md,
    "Kn_GPa_per_nm": Kn, "delta_init_nm": d_i, "t_init_GPa": t_i,
    "t0_tab_GPa": float(tt_tab.max()), "Gc_tab_Jm2": Gc_tab,
    "Ks_max_GPa_per_nm": Ks_max, "L_snap_tab_PBC_nm": M0 / Ks_max,
    "table_D_vs_delta_minus_init_nm": rows,
    "curve_delta_nm": dd_tab.tolist(), "curve_T_GPa": tt_tab.tolist(),
}
OUT.write_text(json.dumps(out, indent=1))
print(f"t0 (MD / tabela)  = {t0:.3f} / {out['t0_tab_GPa']:.3f} GPa")
print(f"Gc (MD / tabela)  = {Gc_md:.4f} / {Gc_tab:.4f} J/m^2")
print(f"Kn = {Kn:.1f} GPa/nm | delta_i = {d_i*1e3:.2f} pm | t_i = {t_i:.3f} GPa ({100*t_i/t0:.1f}% t0)")
print(f"Ks,max = {Ks_max:.1f} GPa/nm -> L_snap (PBC) = M0/Ks,max = {M0/Ks_max:.3f} nm")
print(f"Escrito {OUT.relative_to(ROOT)} ({len(rows)} linhas na tabela de dano)")
