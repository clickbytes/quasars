# Plan tree (registered 2026-12-07, after iteration 3 first batch)

Root question: is the quasar the final stage of a black hole's life? (R1 excluded by constants; H_A vs H_B; owner's H_C1 / H_C2; see `hypothesis.md`.) Detailed gates for each node are written in `plan.md` or the iteration plan **before** the node runs. Process: `framework.md`.

```
ROOT
+-- A literature (iter 3, rest)                         cheap, first
|    A1 P1 reactivation: read abstracts of Rees 1988, Gezari 2021, LaMassa 2015, Ponti 2010 -> closes H_A (gate L3-b)
|    A2 P2/P5 Soltan: integrated quasar light vs local black-hole mass density; efficiency ~0.1 (sources fetched by script, DOI in Crossref)
|    A3 H_C2: abstracts of Rovelli and Vidotto 2014, Haggard and Rovelli 2015 -> testable only if a number or observable is stated (L3-c)
|    A4 L1: can g-dagger follow from gas cooling (Rees and Ostriker 1977; Silk 1977); asymmetric and mirror dark matter (Kaplan, Luty, Zurek 2009)
|    A5 L2: quasar duty cycle, feedback and quenching, Smolin natural selection vs ~2 Msun neutron stars
|    A6 H_D inverse of the singularity (owner's third idea): read Narlikar 1975 and Eardley 1974 (white holes and quasars), the singularity theorems, the torsion bounce (Poplawski 2010 with its erratum) and Smolin 1992; keep only claims that carry a number
+-- B data: more black holes and quasar masses (iter 4)
|    B1 virial masses for ~750k quasars (Wu and Shen 2022): find a reachable mirror, else Shen 2011 / Rakshit 2020 from another host; kill: unreachable -> T1 stays "undecided", recorded
|    B2 more tables: rest of Kormendy and Ho, Bentz and Katz reverberation AGN, SDSS-RM H-alpha, Shen 2024 reverberation
|    B3 stellar: X-ray-binary dynamical masses (Corral-Santana 2016 / BlackCAT), more Gaia black holes
|    B4 positional cross-match (2 arcsec) to replace name matching; close gate C1-e (>= 50 measured quasar masses)
+-- C G0 instrument controls (iter 5), required before models
|    C1 three-energy cold sphere: Jupiter radius and Chandrasekhar limit within factor 2, no fit
|    C2 RAR fit to SPARC reproduces g-dagger within published error; planted-signal positive control
|    kill: failure stops T2 and the RAR part
+-- D T2 cold bodies (iter 6; needs C)
|    NASA Exoplanet Archive + brown dwarfs + Gaia white dwarfs; radius maximum within factor 2; split by composition and irradiation (hot Jupiters inflated; stated before the run)
|    null: model without the electron term / random radius with the same selection
+-- E T1 mass cutoff at King's M_max (iter 7; needs B1)
|    first: own reading of King 2016, equation numbers (today memory only)
|    mass distribution vs no-cutoff extrapolation through flux limit and 0.3-0.5 dex virial scatter; kill: a securely measured luminous hole above 2.7e11 Msun; "undecided" allowed
|    follows lead L-1 (4 DR16Q floors above 5e10)
+-- F T3 fuel axis (iter 8; described, not gated)
|    quasars -> Seyferts -> LINERs -> Sgr A* -> wandering SMBH -> lone stellar holes; recompute Bondi-Hoyle values; figure with King limit
+-- G timeline (iter 9)  timeline.csv + figure, 1e-43 s to 1e100 yr, tags MEASURED / DERIVED / HYPOTHESIS, source and read level per row; add the ratio horizon density / Planck density as a column where it applies (physics.horizon_density_over_planck)
+-- H atlas of all classes (iter 10; needs D, F)  planets, brown dwarfs, white dwarfs, neutron stars, galaxies; eta = 1 boundaries; ternary energy-share figure; mass-radius figure
+-- I synthesis (iter 11)  H_A / H_B / H_C decided or "undecided" with the reason; final report
```

Dependencies: A -> (B, C in parallel) -> D (after C), E (after B1) -> F (after B, E) -> G (parallel with D to F) -> H (after D, F) -> I.

Stop rule: when only owner decisions remain, or a step needs data this machine cannot reach (then recorded in `negatives.md` and the owner is asked for a mirror).
