import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.collections import PolyCollection
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "08_report/figs"
FIG.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.size": 11, "axes.titlesize": 11.5, "axes.labelsize": 11})

# --- FIG 1: (a) System Schematic + (b) Deformed FE mesh with SDEG contour ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.5), gridspec_kw={"width_ratios": [1.05, 1.15]})

ax1.set_xlim(-1.2, 3.6); ax1.set_ylim(-0.7, 5.9); ax1.axis("off")
ax1.set_title("(a) Bicrystal bar geometry and boundary conditions", fontweight="bold", pad=8)
# Bottom grip, Grain 1, GB, Grain 2, Top grip
ax1.add_patch(patches.Rectangle((0.3, 0.0), 1.5, 0.7, fc="#6c757d", ec="k", lw=1.2))
ax1.add_patch(patches.Rectangle((0.3, 0.7), 1.5, 1.85, fc="#e07a5f", alpha=0.85, ec="k", lw=1.1))
ax1.add_patch(patches.Rectangle((0.3, 2.55), 1.5, 0.14, fc="#ffd166", ec="k", lw=1.2))
ax1.add_patch(patches.Rectangle((0.3, 2.69), 1.5, 1.85, fc="#5e72e4", alpha=0.82, ec="k", lw=1.1))
ax1.add_patch(patches.Rectangle((0.3, 4.54), 1.5, 0.7, fc="#6c757d", ec="k", lw=1.2))

ax1.text(1.05, 0.35, "Rigid bottom grip\n(BOT: $u_x=u_y=u_z=0$)", ha="center", va="center", color="w", fontsize=8.5, fontweight="bold")
ax1.text(1.05, 1.62, "Grain 1 ($+18.4^\\circ$)\n$z=[310],\\;x=[\\bar{1}30]$", ha="center", va="center", color="k", fontsize=9.2)
ax1.text(1.05, 3.62, "Grain 2 ($-18.4^\\circ$)\n$z=[3\\bar{1}0],\\;x=[130]$", ha="center", va="center", color="w", fontsize=9.2)
ax1.text(1.05, 4.89, "Rigid top grip / RP\n(TOP: $u_x=u_y=0$, pull $u_z$)", ha="center", va="center", color="w", fontsize=8.3, fontweight="bold")
ax1.annotate("", xy=(1.05, 5.75), xytext=(1.05, 5.26), arrowprops=dict(arrowstyle="-|>", lw=2.0, color="C3"))
ax1.text(1.18, 5.52, "$F_z$ / $u_z$", color="C3", fontsize=10.5, fontweight="bold")
ax1.annotate("$\Sigma 5(310)[001]$ GB\n(FE: COH3D8)", xy=(1.82, 2.62), xytext=(2.18, 2.62),
             va="center", fontsize=9.2, arrowprops=dict(arrowstyle="->", lw=1.2))
ax1.annotate("", xy=(-0.15, 4.54), xytext=(-0.15, 0.70), arrowprops=dict(arrowstyle="<->", lw=1.2))
ax1.text(-0.25, 2.62, "$L_{\\mathrm{mob}}$\n(1–40 nm)", ha="right", va="center", fontsize=9.2)
ax1.annotate("", xy=(1.95, 0.70), xytext=(1.95, 0.0), arrowprops=dict(arrowstyle="<->", lw=1.1))
ax1.text(2.03, 0.35, "Grip\n1.3–1.7 nm\n(CZM ~3 nm)", ha="left", va="center", fontsize=8.5)
ax1.text(2.05, 4.25, "Lateral faces:\nPBC (*EQUATION)\n$L_x\\times L_y$:\n$1.14\\times 1.45$ nm", ha="left", va="top", fontsize=8.8,
         bbox=dict(boxstyle="round,pad=0.3", fc="#f8f9fa", ec="#adb5bd"))
ax1.text(0.3, -0.42, "Tilt axis $y=[001]$ (into page)", fontsize=9.2, style="italic")

# Panel (b): SDEG contour on COH3D8 interface (gci_free_r2_M3)
sd = json.loads((ROOT / "06_abaqus_bars/sdeg_free_M3.json").read_text())
polys, vals = [], []
for el in sd["coh"]:
    pts = np.array(el["pts"])
    bot4 = pts[np.argsort(pts[:, 2])[:4]]
    cx, cy = bot4[:, 0].mean(), bot4[:, 1].mean()
    ang = np.arctan2(bot4[:, 1] - cy, bot4[:, 0] - cx)
    polys.append(bot4[np.argsort(ang), :2])
    vals.append(el["sdeg"])
pc = PolyCollection(polys, array=np.array(vals), cmap="viridis", edgecolor="k", linewidth=0.35)
pc.set_clim(min(vals), max(vals))
ax2.add_collection(pc)
ax2.autoscale_view(); ax2.set_aspect("equal")
cb = fig.colorbar(pc, ax=ax2, fraction=0.046, pad=0.04)
cb.set_label("Cohesive damage variable SDEG", fontsize=10.5)
ax2.set(xlabel="$x$ (nm)", ylabel="$y$ (nm)",
        title=f"(b) FE cohesive interface SDEG (free faces M3, fr. {sd['frame']})")
ax2.text(0.03, 0.04, f"SDEG $\\in [{min(vals):.3f},\\,{max(vals):.3f}]$",
         transform=ax2.transAxes, fontsize=9.5, bbox=dict(fc="w", alpha=0.85, ec="gray"))
fig.tight_layout()
fig.savefig(FIG / "fig01_system_and_sdeg.pdf", bbox_inches="tight")
plt.close(fig)

# --- FIG 6: 4-panel OVITO fracture diagnostics ---
ov = ROOT / "08_report/ovito_frames"
panels = [
    ("panel_a_front.png",       "(a) 0 K equilibrated $\\Sigma 5(310)[001]$\nkite units ($y=[001]$ view)"),
    ("panel_b_Perpective.png",  "(b) 0 K bar ($L=5$ nm): 4-atom\nhalf-plane step ($\\Delta E=2.376$ J/m$^2$)"),
    ("panel_C_Front.png",       "(c) 300 K (10 m/s, $u=0.50$ nm):\natomic bridging in softening tail"),
    ("panel_d_Left.png",        "(d) 300 K $4\\times 4$ ($u=0.67$ nm):\nlocalized crack embryo nucleation"),
]
fig, axes = plt.subplots(2, 2, figsize=(10.6, 8.6))
for ax, (fn, title) in zip(axes.flat, panels):
    im = np.asarray(Image.open(ov / fn).convert("RGB"))
    mask = np.any(im < 248, axis=2)
    ys, xs = np.where(mask)
    pad = 12
    crop = im[max(0, ys.min()-pad):min(im.shape[0], ys.max()+pad),
              max(0, xs.min()-pad):min(im.shape[1], xs.max()+pad)]
    ax.imshow(crop)
    ax.set_title(title, fontsize=11, fontweight="bold", pad=6)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_edgecolor("#ced4da"); sp.set_linewidth(0.9)
fig.tight_layout(pad=1.0)
fig.savefig(FIG / "fig06_ovito_mechanisms.pdf", dpi=300, bbox_inches="tight")
plt.close(fig)
print("OK: fig01_system_and_sdeg.pdf e fig06_ovito_mechanisms.pdf geradas.")
