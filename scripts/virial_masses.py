"""Look up the four L-1 quasars in the Wu and Shen (2022) DR16Q properties catalogue and compute the spin H_E needs.

Usage: python scripts/virial_masses.py PATH_TO_dr16q_prop_*.fits[.gz]
The catalogue (about 1.3 GB, http://quasar.astro.illinois.edu/paper_data/DR16Q/) is not committed. The file used on
2026-12-16 was dr16q_prop_May01_2024.fits.gz, SHA256 97b3b5ec3a7cdd598cf5745540ce0ce36bdc0b0b0b34a67696d59d9f81b287fa.
Needs astropy and numpy. Run with python -I from a directory that holds no other Python files.
"""
import sys
import numpy as np
from astropy.io import fits

sys.path.insert(0, "src")
from quasars import physics  # noqa: E402

NAMES = ["003514.72+151504.1", "011540.51+035643.3", "143917.47+393242.8", "155152.46+191104.0"]
L_EDD_PER_MSUN = 1.26e38      # erg/s per solar mass (the convention of the Eddington floors in data/derived)

d = fits.open(sys.argv[1], memmap=True)[1].data
nm = np.char.strip(d["SDSS_NAME"].astype(str))
print("name,z_sys,logLbol,floor_Msun,logM_virial,err,logM_HB,logM_MgII,logM_CIV,logEdd,lam_from_virial,spin_at_lam1,spin_at_lam,M_max_a0.998")
for n in NAMES:
    i = np.where(nm == n)[0]
    if len(i) != 1:
        print(n, "NOT FOUND", len(i)); continue
    r = d[i[0]]
    lbol = float(r["LOGLBOL"]); floor = 10 ** lbol / L_EDD_PER_MSUN
    lm = float(r["LOGMBH"]); m = 10 ** lm; lam = 10 ** lbol / (L_EDD_PER_MSUN * m)
    s1 = physics.spin_needed(m, 1.0); sl = physics.spin_needed(m, min(lam, 1.0))
    f = lambda c: f"{float(r[c]):.2f}"
    print(",".join(str(x) for x in [n, f"{float(r['Z_SYS']):.3f}", f"{lbol:.2f}", f"{floor:.3g}", f"{lm:.2f}", f"{float(r['LOGMBH_ERR']):.2f}",
          f("LOGMBH_HB"), f("LOGMBH_MGII"), f("LOGMBH_CIV"), f("LOGLEDD_RATIO"), f"{lam:.3f}", s1, sl, f"{physics.king_mmax_spin(0.998, 1.0):.3g}"]))
