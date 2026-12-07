# SDSS DR16Q (eBOSS quasar catalogue, version 4)

- URL: https://data.sdss.org/sas/dr16/eboss/qso/DR16Q/DR16Q_v4.fits (1,718,484,480 bytes)
- Retrieved: 2026-12-07 by `curl`; not committed (git-ignored, in `data/sdss_dr16q/raw/`)
- Checksum: SHA1 9c9db93f1fb23b31576dd04836ede78ff982f9cb, equal to the published `eboss_qso_DR16Q.sha1sum`. SHA256: compute locally with `sha256sum` (not recorded here; the SHA1 was compared with the publisher's file).
- Licence: SDSS public data release (terms on sdss.org; read level memory, to be confirmed before any redistribution).
- Content: 750,414 rows, 183 columns. **It has no black-hole mass columns** (checked by listing the columns). Used here: SDSS_NAME, RA, DEC, Z, M_I, IS_QSO_FINAL.
- M_I is the absolute i-band magnitude at z = 2, H0 = 67.6, Omega_M = 0.31, K-corrections from Richards et al. 2006 table 4; values 1 and 2 mean bad data (datamodel read 2026-12-07, https://data.sdss.org/datamodel/files/BOSS_QSO/DR16Q/DR16Q_v4.html). Read level D for the table, own reading for the datamodel.
- Selection: eBOSS/BOSS/SDSS-I/II quasar targeting; flux limited (i about 21 to 22); not a volume-limited sample. Any test must model this.
- Used for: `data/derived/quasars_dr16q_floor.csv.gz` (git-ignored) via `scripts/build_catalogue.py`.
