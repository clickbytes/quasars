# quasars

Working title: **From singularity to silence**. A spin-off of [clickbytes/seed](https://github.com/clickbytes/seed). It builds (1) an ATLAS: one catalogue of black holes, quasars and other astronomical objects, to place each class relative to the boundaries where two energies balance (eta = 1), and (2) a TIMELINE of the universe from the Big Bang to the evaporation of the largest black holes, every event tagged MEASURED, DERIVED or HYPOTHESIS. Quasars are treated as a phase of the black-hole life cycle: luminous while fed, dark when starved.

Process: seed's [framework-core](https://github.com/clickbytes/seed/blob/master/docs/framework-core.md), with the differences in [docs/framework.md](docs/framework.md). Plan and gates: [docs/plan.md](docs/plan.md).

## State (after iteration 1, 2026-12-07)

1. Framework, plan with gates, records and the docs audit are in place.
2. Catalogue v0.1: 977 objects with published masses (882 stellar holes, 50 dynamical SMBH, 45 quasars) and 748,718 SDSS DR16Q quasars with an Eddington **floor** on mass (not a measured mass).
3. Gates C1-a to C1-d pass; C1-e fails on its strict reading (45 quasar masses, 50 asked) and is recorded in [docs/negatives.md](docs/negatives.md).
4. Not done: G0 models, T1, T2, T3, the timeline, literature passes L1 and L2. The virial-mass quasar catalogue (Wu and Shen 2022) could not be downloaded from the working machine.
5. Repository is private; visibility and name are the owner's decisions.

## Findings (descriptive only; selection limits in the reports)

| # | statement | status | where |
|---|---|---|---|
| 1 | Among 748,718 DR16Q quasars the largest Eddington floor is 7.2e10 Msun; 4 are above 5e10 and none above 2.7e11 (King's limits are memory values, equation numbers not yet verified) | description, floor uncertain by 0.3-0.4 dex | [iter-1 report](docs/iterations/iter-1-report.md) |
| 2 | In SDSS-RM (n = 44) reverberation masses lie 0.30 dex below single-epoch virial masses (median), rms 0.57 dex | description, one sample | [iter-1 report](docs/iterations/iter-1-report.md) |
| 3 | Gravitational-wave remnants in GWOSC reach 223 Msun | description | [iter-1 report](docs/iterations/iter-1-report.md) |

## Layout

`docs/` plan, framework, records, iteration reports. `catalogue/` the catalogue and its column definitions. `timeline/` (planned). `data/<source>/README.md` URL, date, licence, SHA256 per source (raw files are not committed). `scripts/` fetch, build, gates, figures, audit. `src/quasars/` physics formulas. `tests/` pytest. `figures/` PNG.

## Reproduce

```
pip install -e .[test]
python scripts/fetch_gwosc.py data/gwosc
python scripts/fetch_kh13.py data/kormendy_ho_2013
python scripts/fetch_sdssrm.py data/sdssrm_grier2017
# download DR16Q_v4.fits into data/sdss_dr16q/raw/ (see data/sdss_dr16q/README.md; 1.7 GB)
python scripts/build_catalogue.py
python scripts/check_gates.py
python scripts/make_fig_masses.py
pytest && python scripts/audit_docs.py
```
