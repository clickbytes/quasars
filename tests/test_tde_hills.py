"""H_E, E4 (tidal half): ZTF tidal-flare hosts (Yao et al. 2023, Table 5) against the Hills mass."""
import csv
from pathlib import Path
import numpy as np
from quasars import physics as p

ROWS = list(csv.DictReader(open(Path(__file__).resolve().parent.parent / "data/yao2023/table5_mbh.csv")))
LOG = np.array([float(r["log_mbh"]) for r in ROWS])
ERR = np.array([float(r["log_mbh_err"]) for r in ROWS])


def test_table_is_complete():
    assert len(ROWS) == 33 and LOG.max() == 8.23 and LOG.min() == 5.13


def test_own_hills_mass_matches_yao_eq6():          # Yao Eq. 6: 1.1e8 Msun m^(-1/2) r^(3/2)
    assert np.isclose(p.hills_mass_msun(), 1.1e8, rtol=0.05)


def test_no_host_securely_above_the_hills_mass():   # E4: none more than 1 sigma above log M_H(Sun) = 8.06
    z = (LOG - np.log10(p.hills_mass_msun())) / ERR
    assert z.max() < 1.0


def test_high_mass_hosts_are_rare():                # descriptive: 5 of 33 above 10^7.5, none above 10^8.3
    assert (LOG > 7.5).sum() == 5 and (LOG > 8.3).sum() == 0
