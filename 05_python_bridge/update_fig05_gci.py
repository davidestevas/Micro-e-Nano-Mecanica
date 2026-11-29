import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
gci = json.loads((ROOT / "05_python_bridge/gci_r2_summary.json").read_text())
ABQ, FIG = ROOT / "06_abaqus_bars", ROOT / "07_report_figs"

def load_c(jn):
    d = np.loadtxt(ABQ / f"{jn}_curve.csv", delimiter=",", skiprows=1)
    return d[:, 3], d[:, 6]

plt.rcParams.update({"font.size": 9.5, "axes.grid": True, "grid.alpha": 0.28})
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.3))

for jn, lbl, ls in [("gci_pbc_r2_M1","PBC M1 (66 el, 0.50 nm)",":"),
                    ("gci_pbc_r2_M2","PBC M2 (504 el, 0.25 nm)","--"),
                    ("gci_pbc_r2_M3","PBC M3 (3936 el, 0.125 nm)","-")]:
    u, t = load_c(jn)
    ax1.plot(u, t, ls, color="C0", lw=1.7, label=lbl)

for jn, lbl, ls in [("gci_free_r2_M1","Livre M1 (66 el, 0.50 nm)",":"),
                    ("gci_free_r2_M2","Livre M2 (504 el, 0.25 nm)","--"),
                    ("gci_free_r2_M3","Livre M3 (3936 el, 0.125 nm)","-")]:
    u, t = load_c(jn)
    if jn != "gci_free_r2_M3":
        ip = int(np.argmax(t))
        ax1.plot(u[:ip+1], t[:ip+1], ls, color="C3", lw=1.7, label=lbl + " (até pico)")
    else:
        ax1.plot(u, t, ls, color="C3", lw=1.7, label=lbl)

ax1.set(xlim=(0, 1.05), ylim=(0, 17.0), xlabel="Deslocamento total $u$ (nm)", ylabel=r"Tração normal $T_n$ (GPa)",
        title=r"(a) Convergência de malha uniforme ($r=2$, $L=5$ nm, 0 K)")
ax1.legend(loc="lower right", fontsize=7.2)

hs = [0.500, 0.250, 0.125]
gp, gf = gci["pbc_r2"]["u_pk_nm"], gci["free_r2"]["u_pk_nm"]
ax2.plot(hs, [gp["f3_M1"], gp["f2_M2"], gp["f1_M3"]], "C0o-", lw=1.8,
         label=rf"PBC ($p={gp['p_obs']:.2f}$, $\mathrm{{GCI}}_{{21}}={gp['GCI21_pct']:.3f}\%$)")
ax2.axhline(gp["f_ext"], color="C0", ls=":", lw=1.0)
ax2.plot(hs, [gf["f3_M1"], gf["f2_M2"], gf["f1_M3"]], "C3s-", lw=1.8,
         label=rf"Faces livres ($p={gf['p_obs']:.2f}$, $\mathrm{{GCI}}_{{21}}={gf['GCI21_pct']:.3f}\%$)")
ax2.axhline(gf["f_ext"], color="C3", ls=":", lw=1.0)
ax2.axvline(0.234, color="k", ls="-.", lw=1.0, alpha=0.6, label=r"$\ell_{cz}/3 = 0.234$ nm ($E_{[310]}$)")
ax2.invert_xaxis()
ax2.set(xlabel="Tamanho da malha $h$ (nm)", ylabel=r"Deslocamento no pico $u_{\mathrm{pico}}$ (nm)",
        title=r"(b) Refinamento uniforme ($h = 0.50 \to 0.25 \to 0.125$ nm)")
ax2.legend(loc="center right", fontsize=7.5)

fig.tight_layout()
fig.savefig(FIG / "fig05_gci_mesh_convergence.pdf", bbox_inches="tight")
fig.savefig(FIG / "fig05_gci_mesh_convergence.png", dpi=220, bbox_inches="tight")
print("OK: fig05_gci_mesh_convergence atualizada.")
