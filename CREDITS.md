# Credits

This project is in the public domain (CC0 1.0, see [`LICENSE`](LICENSE)). It stands on the work of others, listed here with the licence under which their material is used. Their material is **not** in the public domain: it keeps its own licence, and the files that hold it are marked in [`REUSE.toml`](REUSE.toml).

## Material held in this repository

| Who | What | Where in this repository | Licence |
|---|---|---|---|
| Kormendy and Ho (2013) | dynamical black-hole masses, table 2 (45 elliptical galaxies): parsed numbers only | `data/kormendy_ho_2013/` | LicenseRef-arXiv-nonexclusive-table-values |
| Grier et al. (2017), SDSS-RM | reverberation masses, H-beta table (44 quasars): parsed numbers only | `data/sdssrm_grier2017/` | LicenseRef-arXiv-nonexclusive-table-values |
| GWOSC; LIGO–Virgo–KAGRA collaborations | event list of gravitational-wave black holes (component masses) | `data/gwosc/` | CC-BY-4.0 (read level memory: confirm before redistribution) |
| SDSS DR16Q (Lyke et al. 2020) | DR16Q quasar catalogue: only its README is held; the table is not committed | `data/sdss_dr16q/` | LicenseRef-not-verified |

## Works this project builds on (cited, not copied)

- Kormendy, J. and Ho, L. C. (2013), Annual Review of Astronomy and Astrophysics 51, 511, arXiv:1304.7762: dynamical black-hole masses (table 2). DOI not verified.
- Grier, C. J. et al. (2017), The SDSS Reverberation Mapping Project: H-alpha and H-beta Reverberation Measurements From First-year Spectroscopy and Photometry, arXiv:1711.03114.
- GWOSC (Gravitational-Wave Open Science Center) and the LIGO, Virgo and KAGRA collaborations: the event list in `data/gwosc/`. Cite the GWTC catalogue papers for any use of the masses, as `data/gwosc/README.md` asks.
- SDSS DR16Q, Lyke et al. (2020), the SDSS quasar catalogue, sixteenth data release (DR16Q), version 4; see `data/sdss_dr16q/README.md`. The arXiv or DOI identifier is not recorded here: licence not verified.
- Richards et al. (2006), the K-corrections of the absolute i-band magnitude, table 4, as used for the DR16Q values (cited in `data/sdss_dr16q/README.md`).
- Wu, J. and Shen, Y. (2022), the catalogue of quasar properties from SDSS DR16Q (virial black-hole masses and luminosities), The Astrophysical Journal Supplement Series 263, 42, arXiv:2209.03987; see `data/sdss_dr16q/README.md`. Not in this repository; the table is not committed.
- SDSS DR16 and eBOSS (Ahumada et al. 2020, the sixteenth data release; eBOSS spectra, v5_13_0 reduction, lite format): the spectra used by `scripts/line_check.py`; see `data/sdss_dr16q/README.md`. Not committed. Identifier of the DR16 paper (arXiv:1908.02013) from memory, not yet verified.
- Jun, H. D. et al. (2017), "The Most Massive Active Galactic Nuclei at 1 < z < 2", arXiv:1611.04468 (accepted version, 2017 Feb; title and arXiv number read in the PDF, journal not recorded): cited in `docs/hypothesis.md` for its caution on masses from lines wider than 8000 km/s; none of the quasars of section 10.6 is among its 26 targets.
