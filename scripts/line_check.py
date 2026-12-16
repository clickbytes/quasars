"""A170: do the high-mass candidates have a broad line to measure? Equivalent width of C IV or Mg II for the 20 quasars that need spin > 0, and for controls.

Usage: python -I scripts/line_check.py CATALOGUE.fits[.gz] SPECDIR
Downloads the SDSS DR16 "lite" spectrum of each object into SPECDIR (about 220 kB each; not committed) and measures the rest-frame equivalent width of the line
that gave the mass, over 1500-1600 A (C IV, continuum windows 1445-1465 and 1690-1710 A) or 2700-2900 A (Mg II, windows 2150-2250 and 3000-3100 A).
Candidates: masses above M_max(a = 0, own lambda) (as in scripts/scan_virial.py). Controls: 12 random objects per line with a valid mass and the same line, same z range, fixed seed.
A catalogue mass from a line whose equivalent width is a few A or less comes from a featureless spectrum (BL Lac or weak-line quasar), where a line width is not measurable.
"""
import sys, hashlib, urllib.request
from pathlib import Path
import numpy as np
from astropy.io import fits
sys.path.insert(0, "src")
from quasars import physics  # noqa: E402

cat, spec_dir = sys.argv[1], Path(sys.argv[2]); spec_dir.mkdir(parents=True, exist_ok=True)
d = fits.open(cat, memmap=True)[1].data
lm = np.array(d["LOGMBH"], float); lb = np.array(d["LOGLBOL"], float); er = np.array(d["LOGMBH_ERR"], float)
civ = np.array(d["LOGMBH_CIV"], float) > 0; mg = np.array(d["LOGMBH_MGII"], float) > 0; z = np.array(d["Z_SYS"], float)
ok = (lm > 5) & (lb > 40) & (er > 0) & (er < 5)
lam = np.clip(10 ** (lb - np.log10(1.26e38) - lm), 1e-4, 1.0)
cand = np.where(ok & (10 ** lm > physics.king_mmax_spin(0.0, lam)))[0]
rng = np.random.default_rng(1)
def controls(line):
    pool = np.where(ok & line & (z > 1.5) & (z < 5.2))[0]
    return rng.choice(pool, 12, replace=False)
URLS = ["https://data.sdss.org/sas/dr16/eboss/spectro/redux/v5_13_0/spectra/lite/{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits",
        "https://data.sdss.org/sas/dr16/sdss/spectro/redux/26/spectra/lite/{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits"]
def fetch(i):
    p, m, f = int(d["PLATE"][i]), int(d["MJD"][i]), int(d["FIBERID"][i]); out = spec_dir / f"spec-{p:04d}-{m}-{f:04d}.fits"
    if not out.exists() or out.stat().st_size < 100000:
        for u in URLS:
            try:
                b = urllib.request.urlopen(u.format(p=p, m=m, f=f), timeout=90).read()
                if len(b) > 100000: out.write_bytes(b); break
            except Exception:
                pass
    return out if out.exists() and out.stat().st_size > 100000 else None
def ew(path, zz, civline):
    h = fits.open(path)[1].data; w = 10 ** h["loglam"] / (1 + zz); fl = np.array(h["flux"], float)
    cw = [(1445, 1465), (1690, 1710)] if civline else [(2150, 2250), (3000, 3100)]; lw = (1500, 1600) if civline else (2700, 2900)
    if w.min() > cw[0][0] or w.max() < max(lw[1], cw[1][1]): return None
    sel = np.zeros(len(w), bool)
    for a, b in cw: sel |= (w > a) & (w < b)
    if sel.sum() < 10: return None
    c = np.polyfit(w[sel], fl[sel], 1); m = (w > lw[0]) & (w < lw[1])
    return float(np.trapezoid(fl[m] / np.polyval(c, w[m]) - 1, w[m]))
def row(i, tag):
    civline = bool(civ[i]); p = fetch(i)
    e = ew(p, z[i], civline) if p else None
    sha = hashlib.sha256(p.read_bytes()).hexdigest()[:8] if p else "-"
    print(f"{tag},{str(np.char.strip(d['SDSS_NAME'][i]))},{z[i]:.2f},{'CIV' if civline else 'MgII'},{lm[i]:.2f},{'' if e is None else f'{e:.1f}'},{sha}")
print("group,name,z,line,logM,EW_rest_A,spec_sha8")
for i in cand: row(i, "cand")
for line in (civ, mg & ~civ):
    for i in controls(line): row(i, "ctrl")
