"""A168: how many quasars above the H_E mass limit does measurement scatter alone produce?

Usage: python -I scripts/bias_model.py PATH_TO_dr16q_prop_*.fits[.gz] [SIGMA_DEX]
Model, per bin of log L_bol: the true log M is Gaussian with the observed mean and a width sqrt(s^2 - sigma^2) (s = observed width, sigma = scatter),
truncated above at H_E's limit M_cut(L) (spin a, own lambda = L / (1.26e38 M) capped at 1, so M_cut solves M = M_max(a, L / (1.26e38 M))); the observed
log M = true + N(0, sigma). The expected number of observed masses above M_cut is compared with the observed number.
Caveat: the virial mass is built from the same L_bol (M ~ L^0.5 FWHM^2), so the errors are correlated with L; this model ignores that.
"""
import sys
import numpy as np
from math import erf, sqrt
from astropy.io import fits
sys.path.insert(0, "src")
from quasars import physics  # noqa: E402

SIGMA = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
d = fits.open(sys.argv[1], memmap=True)[1].data
lm = np.array(d["LOGMBH"], float); lb = np.array(d["LOGLBOL"], float); er = np.array(d["LOGMBH_ERR"], float)
ok = (lm > 5) & (lb > 40) & (er > 0) & (er < 5)
lm, lb = lm[ok], lb[ok]
Phi = np.vectorize(lambda x: 0.5 * (1 + erf(x / sqrt(2))))

def log_cut(logL, a):
    lo, hi = 8.0, 13.0                      # solve M = M_max(a, lambda(M)); f(M) = M_max - M is decreasing in M
    for _ in range(60):
        mid = 0.5 * (lo + hi); lam = min(10 ** (logL - np.log10(1.26e38) - mid), 1.0)
        lo, hi = (mid, hi) if physics.king_mmax_spin(a, lam) >= 10 ** mid else (lo, mid)
    return 0.5 * (lo + hi)

for a in (0.0, 0.998):
    tot_obs = tot_exp = 0.0
    for lo in np.arange(45.0, 49.0, 0.25):
        s = (lb >= lo) & (lb < lo + 0.25)
        if s.sum() < 200: continue
        mu, sd = lm[s].mean(), lm[s].std(); cut = log_cut(lo + 0.125, a)
        tsd = max(np.sqrt(max(sd ** 2 - SIGMA ** 2, 0.0)), 0.05)
        t = np.linspace(mu - 6 * tsd, min(mu + 6 * tsd, cut), 4000)
        w = np.exp(-0.5 * ((t - mu) / tsd) ** 2); w /= w.sum()
        p = float((w * (1 - Phi((cut - t) / SIGMA))).sum())
        obs = int((lm[s] > cut).sum()); exp = p * s.sum(); tot_obs += obs; tot_exp += exp
        if obs or exp > 0.5: print(f"a={a} logL {lo:.2f}-{lo + 0.25:.2f} n={s.sum()} cut logM={cut:.2f} observed above={obs} expected from scatter={exp:.1f}")
    print(f"a={a}: observed above the limit {tot_obs:.0f}, expected from scatter alone {tot_exp:.1f} (sigma {SIGMA} dex)")
