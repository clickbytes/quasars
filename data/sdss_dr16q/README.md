# SDSS DR16Q (eBOSS quasar catalogue, version 4)

- URL: https://data.sdss.org/sas/dr16/eboss/qso/DR16Q/DR16Q_v4.fits (1,718,484,480 bytes)
- Retrieved: 2026-12-07 by `curl`; not committed (git-ignored, in `data/sdss_dr16q/raw/`)
- Checksum: SHA1 9c9db93f1fb23b31576dd04836ede78ff982f9cb, equal to the published `eboss_qso_DR16Q.sha1sum`. SHA256: compute locally with `sha256sum` (not recorded here; the SHA1 was compared with the publisher's file).
- Licence: SDSS public data release (terms on sdss.org; read level memory, to be confirmed before any redistribution).
- Content: 750,414 rows, 183 columns. **It has no black-hole mass columns** (checked by listing the columns). Used here: SDSS_NAME, RA, DEC, Z, M_I, IS_QSO_FINAL.
- M_I is the absolute i-band magnitude at z = 2, H0 = 67.6, Omega_M = 0.31, K-corrections from Richards et al. 2006 table 4; values 1 and 2 mean bad data (datamodel read 2026-12-07, https://data.sdss.org/datamodel/files/BOSS_QSO/DR16Q/DR16Q_v4.html). Read level D for the table, own reading for the datamodel.
- Selection: eBOSS/BOSS/SDSS-I/II quasar targeting; flux limited (i about 21 to 22); not a volume-limited sample. Any test must model this.
- Used for: `data/derived/quasars_dr16q_floor.csv.gz` (git-ignored) via `scripts/build_catalogue.py`.
- The M_I-based Eddington floors were rebuilt on 2026-12-16 after a factor-3 correction of `physics.lbol_from_mi_z2` (`docs/hypothesis.md`, section 10.10).

## Wu and Shen (2022) properties catalogue

- URL: http://quasar.astro.illinois.edu/paper_data/DR16Q/
- File: `dr16q_prop_May01_2024.fits.gz`, 1,326.6 MB
- SHA256: 97b3b5ec3a7cdd598cf5745540ce0ce36bdc0b0b0b34a67696d59d9f81b287fa
- Retrieved: 2026-12-16 by `curl`; not committed.
- Licence: not stated (checked on 2026-12-16 at https://github.com/QiaoyaWu/sdss4_dr16q_tutorial, the authors' repository, which states no licence for the code or the data).
- Content: 750,414 rows, one per DR16Q quasar, with the properties of Wu and Shen (2022), ApJS 263, 42, arXiv:2209.03987.
- Columns used: LOGLBOL, LOGMBH, LOGMBH_HB, LOGMBH_MGII, LOGMBH_CIV and their error columns, LOGLEDD_RATIO, LOGL2500, LOGL3000, Z_SYS, PLATE, MJD, FIBERID.
- Caveats:
  - The error columns can hold placeholder values of 0 or -1; treat them as missing, not as errors.
  - The authors' README (May 2025) warns that for objects at z < 0.7 the LogLbol values "do not follow the intended methodology"; they were computed from the 5100 A luminosity rather than from 3000 A. Recompute LogLbol from LOGL3000 for those objects if they are used.
  - Masses and luminosities are single-epoch virial estimates with about 0.4 dex scatter; they are not dynamical masses.

## SDSS DR16 spectra (lite)

- Source: https://data.sdss.org/sas/dr16/eboss/spectro/redux/v5_13_0/spectra/lite/PLATE/spec-PLATE-MJD-FIBER.fits
- Downloaded for `scripts/line_check.py` (results in `catalogue/line_check_2026-12-16.csv`); not committed.
