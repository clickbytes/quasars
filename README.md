# From singularity to silence: are quasars the final stage of a black hole's life?

*Author and initiator: **Pawel Potepa**. A research repository, open for everyone (spin-off of [clickbytes/seed](https://github.com/clickbytes/seed)). Status: early; one data iteration and a registered hypothesis. Nothing here is peer reviewed. Every number carries a source and a read level (see [docs/framework.md](docs/framework.md)).*

## Abstract

Quasars are the brightest persistent sources in the universe, and black holes are what powers them. We ask whether the quasar is the **final stage** of a black hole's life. We separate three readings of "final" (end of existence, last luminous stage, end of the growth phase), register predictions and kill conditions before testing ([docs/hypothesis.md](docs/hypothesis.md)), and assemble one catalogue of black holes and quasars with the provenance of every mass ([catalogue/](catalogue/catalogue.md)). So far: (i) from constants alone, the quasar phase is about 1e-87 of the Hawking lifetime of a 1e9 solar-mass hole, so the quasar cannot be the end of a black hole's existence; (ii) the catalogue holds 977 objects with published masses and 748,718 SDSS quasars with an Eddington floor on mass; (iii) the test that separates "last luminous stage" from "phase that can relight" (reactivation of dormant holes) is a literature check not yet done. Reading the abstracts of the key papers shows that dormant holes do relight (tidal disruptions, changing-look nuclei), which excludes the strong "final stage" claim and favours "a phase set by fuel".

## 1. Question and hypotheses

Owner's question: what is the relation between quasars and black holes, and can quasars be the final stage of black holes' lives?

| | claim | status |
|---|---|---|
| R1 end of existence | the quasar phase is the end of the hole | **excluded by constants** (section 3.1) |
| H_A, R2 last luminous stage | after the quasar phase the hole stays dark for ever | **excluded as stated** (iteration 3b: dormant holes do relight; abstract-level reading) |
| H_B, R3 phase set by fuel | luminous while fed, dark when starved, may relight; above a maximum mass no luminous disc forms (King) | supported (abstract-level); the Soltan link (P2) still to do |
| H_C (owner, second) | H_C1 a star torn apart outside the horizon relights a dormant hole; H_C2 matter returns from inside the horizon (bounce) | H_C1 supported provisionally (tidal disruptions, titles verified); H_C2 excluded as quasar fuel by timescale in the Planck-star version, open for primordial holes ([hypothesis sections 7 and 8](docs/hypothesis.md)) |
| H_D (owner, third) | the singularity has an inverse (white hole, past singularity, bounce, new universe) | registered as a research direction; no test until a source gives a number ([hypothesis section 9](docs/hypothesis.md)) |
| H_E (owner, fourth) | pressure no longer holds the mass: above King's M_max (5e10 to 2.7e11 Msun) Toomre's Q < 1 outside the innermost orbit, no luminous disc forms, and the quasar phase was the hole's last luminous stage (King 2016 already states this); tidal relighting stops above the Hills mass (1.1e8 Msun for the Sun) | E1, E2 held (King's Eq. 6 reproduced, Hills mass derived); E4 tidal half consistent with ZTF hosts (no own null); E5: on the old floors (three times too high, corrected 2026-12-16) the four L-1 quasars needed prograde spin 0.40 to 0.66; on the corrected floors none needs spin ([hypothesis 10.10](docs/hypothesis.md)); 10.5: King's spin normalisation does not follow from the King and Pringle 2006 relations he cites; lead L-1 closed as an error of the conversion, lead L-2 open ([hypothesis section 10](docs/hypothesis.md)) |
| H0 | no common engine-plus-fuel axis; different kinds of object | tested only descriptively (section 3.3) |

Predictions P1 to P5, kill conditions and priors: [docs/hypothesis.md](docs/hypothesis.md), registered before the tests.

## 2. Data and methods

Catalogue v0.1 ([catalogue/catalogue.md](catalogue/catalogue.md); sources with URL, date, licence and checksum in `data/*/README.md`):

| class | rows | method | source |
|---|---|---|---|
| stellar holes from gravitational waves | 877 (594 components, 283 remnants) | gw | GWOSC event list |
| stellar holes, other | 5 | various | typed from memory |
| supermassive holes, dynamical | 50 | dynamical | Kormendy and Ho 2013 table 2; typed anchors |
| quasars, reverberation | 44 | reverberation | Grier et al. 2017 (SDSS-RM) |
| quasars, bulk | 748,718 | **floor on mass** (L_bol at lambda_Edd = 1) | SDSS DR16Q v4 |

Formulas from CODATA constants in [src/quasars/physics.py](src/quasars/physics.py), tested against control values. Process: plan with gates written before runs, instrument controls, records of failures ([docs/negatives.md](docs/negatives.md)).

## 3. Results so far

![mass census](figures/fig1-mass-census.png)

**3.1 Lifetime ratio (DERIVED).** Hawking lifetime 2.1e94 yr for 1e9 Msun; a quasar phase of 1e8 yr is 5e-87 of it (1e6 Msun: 5e-78). Order of magnitude; no greybody factors.

**3.2 Mass census (description).** The largest Eddington floor among DR16Q quasars is 2.4e10 Msun (log 10.38, J003514.72+151504.1 at z = 5.1); no floor exceeds M_max(a = 0) = 3.6e10 Msun or King's absolute maximum of 2.7e11 (King's limit is a memory value). The floor is uncertain by 0.3 to 0.4 dex and the sample is flux limited, so this does not test the cutoff ([iteration 1 report](docs/iterations/iter-1-report.md)). The earlier 7.2e10 and the four quasars above 5e10 came from a factor-3 error in the luminosity conversion, corrected 2026-12-16 ([hypothesis section 10.10](docs/hypothesis.md)).

**3.3 Fuel axis, partial.** SDSS-RM reverberation quasars sit at median log(L/L_Edd) = -1.05 (16 to 84%: -1.74 to -0.40, n = 44). Dormant holes such as Sgr A* (about 1e-9, memory) are not in a quasar survey by construction, so the gap in the figure below is selection, not physics ([iteration 2 report](docs/iterations/iter-2-report.md)).

![Eddington axis](figures/fig2-eddington-axis.png)

## 4. Discussion (with the limits)

If the reactivation cases I know (tidal-disruption flares in quiescent galaxies, changing-look nuclei, echoes of past activity in the Galactic centre) hold up under citation, the answer is: **the quasar is not the final stage; it is a phase of fuelled growth through which massive holes pass, followed by dormancy that can end.** The true end of a black hole is evaporation, after 1e67 to 1e100 yr. The Soltan argument (not yet checked here) would make quasars an *early* stage of most massive holes. These are memory-level statements until iteration 3 reads and cites them.

Limits: the quasar bulk has no measured masses (the Wu and Shen 2022 catalogue could not be downloaded, N2); the quasar bolometric correction is from memory; catalogue rows from gravitational waves are not independent objects; reverberation samples favour short lags.

## 5. Next

Iteration 3: literature for P1 and P2 with DOIs checked. Then G0 controls, cold bodies (T2), the mass cutoff (T1) when a virial-mass catalogue is reachable, the timeline.

## Reproduce

```
pip install -e .[test]
python scripts/fetch_gwosc.py data/gwosc
python scripts/fetch_kh13.py data/kormendy_ho_2013
python scripts/fetch_sdssrm.py data/sdssrm_grier2017
# download DR16Q_v4.fits into data/sdss_dr16q/raw/ (see data/sdss_dr16q/README.md; 1.7 GB)
python scripts/build_catalogue.py && python scripts/check_gates.py
python scripts/make_fig_masses.py && python scripts/make_fig_edd_axis.py
pytest && python scripts/audit_docs.py
```

Layout: `docs/` plan, hypothesis, framework, records, iteration reports; `catalogue/`; `data/<source>/README.md` (raw files are not committed); `scripts/`; `src/quasars/`; `tests/`; `figures/`; `timeline/` (planned).

<!-- related:start · generated from the relations registry of clickbytes/clickbytes; do not edit -->
## Related projects

Projects of the same lab that this one continues, uses or is used by. The list is generated from [`relations.toml`](https://github.com/clickbytes/clickbytes/blob/main/relations.toml); the terms are in the [glossary](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md).

| Project | Relation | What it means here |
|---|---|---|
| [SEED](https://github.com/clickbytes/SEED) | is a spin-off of | Started from the owner's question inside SEED and moved to its own repository. |
| [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) | sibling of | Held as a submodule of the proposal; no results flow either way yet. |
| [HRCM (time-matters)](https://github.com/clickbytes/time-matters) | sibling of | Siblings through SEED; no direct link between the two programmes. |

<!-- related:end -->

## Authorship and citation
The question, the idea and the direction of this work are by **Pawel Potepa**; the repository was built with the help of Claude (Anthropic), which is credited in the commit trailers. The work is meant for everyone.

Cite with [CITATION.cff](CITATION.cff).

## Licence

Public domain. Everything written for this project (text, data and code) is dedicated to the public domain under [CC0 1.0](LICENSE): no rights are claimed, and anyone may copy, change and use it for any purpose without asking. Third-party material keeps its own licence; it is listed in [`CREDITS.md`](CREDITS.md) and marked file by file in [`REUSE.toml`](REUSE.toml).

If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3

## Related research proposal

[Material time — source variability controls](docs/material-time.md) describes the proposed comparison and its limits.
