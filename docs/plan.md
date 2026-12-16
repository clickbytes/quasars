# Plan (committed before any run, 2026-12-07)

Working title: **From singularity to silence**. Spin-off of [clickbytes/seed](https://github.com/clickbytes/seed). Owner's instruction for this phase (2026-12-07): create the working framework and **assemble as many black holes as possible together with quasars** in one catalogue. This is the order of work; each iteration is a branch and a pull request.

| iter | what | seed relation | status |
|---|---|---|---|
| 1 | skeleton, framework, this plan; census C1: black-hole + quasar catalogue v0.1 | F5 (astrophysical scaling atlas), lead 44 | done (gate C1-e failed on strict reading, N1) |
| 2 | research form: hypothesis registered (`hypothesis.md`), README as a paper, partial Eddington axis (figure 2); repository made public | none | done (owner's decision 2026-12-07) |
| 3 | literature L2 first for P1 (reactivation of dormant holes), P2 (Soltan), then L1; DOIs checked in Crossref | none | planned |
| 4 | G0 instrument controls (three-energy cold sphere; RAR fit) | iter 112, iter 114 | planned |
| 5 | T2 cold bodies | iter 148 | planned |
| 6 | T1 cutoff of black-hole masses at King's M_max | none | planned |
| 7 | timeline v0.1, figures, T3 axis | none | planned |

Renumbered on 2026-12-07 at the owner's request: the hypothesis "are quasars the final stage of a black hole?" became iteration 2; the items that were 2 to 6 moved to 4 to 7 plus the literature pass as 3. The section headings below keep their original names ("Iteration 2: G0" is now iteration 4, and so on).

## Iteration 1: census C1 (described, not gated as physics; gated as data integrity)

**Question.** How many black holes with a measured mass, and how many quasars with a black-hole mass and luminosity, can be put into one table with honest provenance, so that Eddington ratio and the King limit can be drawn on one figure?

**Literature first.** The sources below are known to exist (memory, read level *memory* until the table is opened; each is verified by download in step 5 and its row in `data/<source>/README.md` gets level D). No claim rests on this list.

| class | candidate source | mass method |
|---|---|---|
| quasars, ~750k | SDSS DR16Q Wu and Shen 2022 property catalogue (VizieR J/ApJS/263/42) | single-epoch virial, scatter ~0.3-0.5 dex |
| quasars, ~100 | SDSS-RM reverberation (Grier et al. 2017; Shen et al. 2024) | reverberation |
| AGN, low z | AGN Watch / Bentz and Katz 2015 AGN Black Hole Mass Database | reverberation |
| quiescent and active nearby holes | Kormendy and Ho 2013; van den Bosch 2016; Sahu et al. 2019 (compilations) | dynamical |
| stellar holes, X-ray binaries | BlackCAT; WATCHDOG (Tetarenko et al. 2016); Corral-Santana et al. 2016 | dynamical |
| stellar holes, mergers | GWTC (GWOSC event tables) | gw |
| dormant stellar holes | Gaia BH1, BH2, BH3 (El-Badry et al. 2023; Gaia Collaboration 2024) | astrometric orbit |
| lone hole | OGLE-2011-BLG-0462 (Sahu et al. 2022; Lam et al. 2022) | microlensing |
| ultra-massive | TON 618, Holm 15A, others as single rows with their own method | various |

**Rules.**
1. One row per object per source; a merged view picks one value by the mass-method ladder (`framework.md` section 2). Raw rows are never overwritten.
2. Columns are fixed in `catalogue/catalogue.md` before values are computed. Derived columns (`L_Edd`, `lambda_Edd = L_bol/L_Edd`, `r_s`, `compactness`) are computed by `src/quasars/` from the stated formulas, never typed.
3. Data are downloaded by script; raw files are not committed; SHA256, URL, date and licence go in the source README.
4. Values typed by hand (anchors, ultra-massive singles) carry read level *memory* or *search summary* and are marked `anchor=True`; they never decide a gate.

**Gates (data integrity, all decided by script in `tests/` and `scripts/audit_docs.py`).**
- C1-a Provenance: 100% of rows have `source_id`, `read_level`, `mass_method`; zero tolerance.
- C1-b Recomputation: `L_Edd = 4 pi G M m_p c / sigma_T` recomputed for every row agrees with the stored value to 1e-6 relative; physical ranges: stellar 1 to 150 Msun, SMBH 1e4 to 1e12 Msun, otherwise the row is flagged, not deleted.
- C1-c Duplicates: objects present in two or more sources are matched (2 arcsec; name where a position is missing). The count of matches and of conflicting masses (difference above 0.5 dex) is reported, not hidden.
- C1-d **Instrument control (G0 for the census):** five anchor objects are recovered from the downloaded tables or typed anchors and agree with their published mass within the published error: Sgr A* (about 4.3e6 Msun), M87 (about 6.5e9), Cyg X-1 (about 21), GW150914 remnant (about 62), one SDSS-RM object against its virial value. Anchor values are memory until read; a mismatch is recorded, not tuned away.
- C1-e Reach: v0.1 is called complete enough to proceed if three classes each have at least 50 rows and the quasar table has at least 1e5. **Kill condition:** if the quasar catalogue cannot be downloaded by script, the quasar part is cut to the reverberation sample and the failure is written in `negatives.md`.

**Null.** None: a census makes no physical claim. Every statement in the README findings table that follows from it is labelled *description*, with its selection limit.

**Limits known before the run.** The quasar sample is flux-limited and sets the upper envelope by selection, not by physics. Virial masses are biased high at the bright end (Malmquist/Eddington). Gravitational-wave masses are source-frame component masses with their own posteriors. Dynamical SMBH masses are biased to massive, nearby, resolved galaxies.

## Iteration 2: G0 (required before any model result)

- Three-energy cold sphere (electron degeneracy with exact relativistic Fermi-gas mean, Coulomb lattice 0.9 alpha hbar c / r_s, self-gravity 3/5 G M^2/R) reproduces Jupiter's radius and the Chandrasekhar limit **within a factor 2 with no fitted parameter**; positive control: at mu_e = 2 it gives a limiting mass near 1.5 Msun.
- RAR fit to SPARC reproduces g-dagger = 1.20 +- 0.02 (rand) +- 0.24 (sys) e-10 m/s^2 within the published error. Positive control: the fit recovers a planted g-dagger from synthetic data with injected scatter.
- Kill: either failure stops T2 (and the RAR part of the atlas) until written up in `negatives.md`.

## Iteration 3: T2 cold bodies (registered)

- Data: NASA Exoplanet Archive (mass and radius measured), a brown-dwarf compilation, Gaia white dwarfs with masses. Selection and inflation stated in the plan of iteration 3.
- Gate: observed radius maximum lies within a factor 2 of the model's mass and radius; residuals split by composition and irradiation (hot Jupiters are inflated; stated before the run).
- Null: the same model with the electron term removed or replaced by a log-uniform radius, built with the same selection function.

## Iteration 4: T1 mass cutoff (registered)

- Data: the census quasar table (virial masses) and the dynamical masses of the heaviest holes.
- Null: the same mass distribution extrapolated without a cutoff, passed through the survey flux limit and a lognormal virial scatter of 0.3 to 0.5 dex.
- Kill: a luminous hole securely above 2.7e11 Msun (secure = dynamical or reverberation, not single-epoch alone). "Undecided" is an acceptable recorded outcome. King's equation numbers are verified by own reading before any gate uses them.

## Iterations 5 and 6

Timeline (`timeline/timeline.csv`, tags MEASURED / DERIVED / HYPOTHESIS, each with source and read level) and T3 (described, not gated). L1 and L2 are literature only; they close by citation or record what is in print. DOIs are checked in Crossref and for retractions before citation.

**2026-12-16, H_E checks 10.6 to 10.10.** Done: the four L-1 quasars and the whole Wu and Shen (2022) catalogue screened against M_max (10.6); a Gaussian scatter model of the mass tail rejected (10.7); the 20 candidates tested for a measurable line (10.8: 9 of 18 without one, 0 of 24 controls); the repository's L_bol found 0.50 dex above the catalogue's, the cause a factor 3 in `lbol_from_mi_z2` (10.9, 10.10), corrected with a test and the summary table rebuilt (no floor above M_max(a = 0)). Next: derive the factor 3 from Richards et al. 2006; independent near-infrared masses for the seven candidates with a normal line. The lognormal null of iteration 4 should be revisited in the light of 10.7.

**Status 2026-12-16: parked by the author** ("do not develop this direction"). No further iterations are planned; the results stand as recorded in `hypothesis.md` section 10 and `leads.md`. The iteration 4 text above still names the lognormal null that section 10.7 rejected; it is left as written.
