"""Figure 2 (partial T3 axis): Eddington ratio of SDSS-RM reverberation quasars, with typed reference points that are NOT measured here."""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
c = pd.read_csv(ROOT / "catalogue/catalogue.csv"); r = c[c.subclass == "sdss_rm"].dropna(subset=["log_lambda_edd"])
print(len(r), "RM quasars; log lambda_Edd median %.2f, 16-84%%: %.2f..%.2f, min %.2f max %.2f" % (r.log_lambda_edd.median(), *np.percentile(r.log_lambda_edd, [16, 84]), r.log_lambda_edd.min(), r.log_lambda_edd.max()))
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(6.4, 3.6))
ax.hist(r.log_lambda_edd, bins=np.arange(-4, 1.01, 0.25), color="#f58518", label=f"SDSS-RM quasars, measured here (n={len(r)})")
ref = [(-8.7, "Sgr A*, about 1e-9 (memory)", "#4c78a8"), (-3.2, "7 Msun hole, dense cloud, 1e-3 to 1e-4 (owner-session value)", "#54a24b"), (-13.7, "7 Msun hole, warm ISM, 1e-14 (owner-session value)", "#e45756")]
for x, t, col in ref: ax.axvline(x, color=col, lw=1.6, label=t)
ax.axvline(-2, color="k", ls="--", lw=.8, label="1% Eddington (radiatively inefficient below; memory)")
ax.set_xlim(-14.5, 1); ax.set_ylim(0, 10); ax.set_xlabel("log10 L_bol / L_Edd"); ax.set_ylabel("quasars per 0.25 dex")
ax.legend(frameon=False, fontsize=7, loc="upper left"); ax.set_title("Fuel axis (partial T3): only the orange bars are measured here", loc="left", fontsize=9)
fig.tight_layout(); fig.savefig(ROOT / "figures/fig2-eddington-axis.png", dpi=200)
