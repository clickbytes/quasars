"""Figure 1: black-hole mass census by class, with the Eddington floor of DR16Q quasars and King's limits (memory-level)."""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from quasars import physics as p
c = pd.read_csv(ROOT / "catalogue/catalogue.csv"); q = pd.read_csv(ROOT / "data/derived/quasars_dr16q_floor.csv.gz", usecols=["log_mfloor"])
plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(2, 1, figsize=(6.4, 5.6), sharex=True, gridspec_kw={"height_ratios": [1, 1.2]})
bins = np.arange(0, 12.01, 0.25)
ax[0].hist(q.log_mfloor, bins=bins, color="#4c78a8"); ax[0].set_yscale("log")
ax[0].set_ylabel("DR16Q quasars per 0.25 dex")
ax[0].set_title("Quasars: Eddington floor on mass (L_bol from M_i, lambda_Edd = 1)" + chr(10) + "A floor with ~0.3-0.4 dex uncertainty, not a measured mass", loc="left")
cols = {"stellar_bh": "#e45756", "smbh": "#54a24b", "quasar": "#f58518"}; lab = {"stellar_bh": "stellar (GW, X-ray, Gaia, lensing)", "smbh": "SMBH, dynamical", "quasar": "quasars, reverberation + virial"}
for k, g in c.groupby("cls"): ax[1].hist(g.log_mass, bins=bins, color=cols[k], alpha=.85, label=f"{lab[k]} (n={len(g)})")
ax[1].set_yscale("log"); ax[1].set_ylabel("measured masses per 0.25 dex"); ax[1].set_xlabel("log10 M / Msun")
for a in ax:
    a.axvline(np.log10(p.king_mmax_msun()), color="k", ls="--", lw=.8); a.axvline(np.log10(p.KING_ABSOLUTE_MAX_MSUN), color="k", ls=":", lw=.8)
ax[1].text(np.log10(5e10) - .05, ax[1].get_ylim()[1] * .5, "King M_max 5e10 (memory)", rotation=90, ha="right", va="top", fontsize=7)
ax[1].text(np.log10(2.7e11) + .05, ax[1].get_ylim()[1] * .5, "absolute 2.7e11 (memory)", rotation=90, ha="left", va="top", fontsize=7)
ax[1].legend(fontsize=7, frameon=False, loc="upper center"); fig.tight_layout(); fig.savefig(ROOT / "figures/fig1-mass-census.png", dpi=200)
