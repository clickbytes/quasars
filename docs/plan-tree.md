# Execution tree (rebuilt 2026-12-07, after iteration 3 batch 3)

Root question: is the quasar the final stage of a black hole's life? Verdicts so far: R1 excluded by constants; H_A strong form excluded at abstract level; H_B supported; H_C1 supported; H_C2 not a quasar fuel (timescale); H_D open until a source gives a number. See `hypothesis.md`. Gates for each node are written in `plan.md` or the iteration plan **before** the node runs. Process: `framework.md`. This file replaces the earlier tree and is the single source of truth. One branch and one PR per wave.

```
ROOT
+-- WAVE 0 done: iter 1 skeleton + catalogue | iter 2 hypothesis | iter 3a-c literature, H_C, H_D
+-- WAVE 1 literature without data (branch iter-3d-literature; needs nothing)
|    1.1 A2 Soltan: src/quasars/soltan.py, integrated quasar light vs local black-hole mass density
|         gate: radiative efficiency implied by the numbers lies in 0.05-0.3; control on a synthetic population
|         kill: source numbers unreachable -> record "memory only", P2 stays open
|    1.2 A1 P1 reactivation: abstracts of Rees 1988, Gezari 2021, LaMassa 2015, Ponti 2010 (gate L3-b, closes H_A)
|    1.3 A3 H_C2: abstracts of Rovelli and Vidotto 2014, Haggard and Rovelli 2015 (L3-c: is a number stated)
|    1.4 A6 H_D: abstracts of Narlikar 1975, Eardley 1974, Poplawski 2010 (with erratum), Smolin 1992 (is there a testable number)
|    1.5 A4 L1: g-dagger from gas cooling (Rees and Ostriker 1977, Silk 1977); mirror dark matter (Kaplan, Luty, Zurek 2009)
|    1.6 A5 L2: quasar duty cycle and feedback; Smolin vs ~2 Msun neutron stars
+-- WAVE 2 data and instrument, in parallel
|    branch iter-4-data
|      2.1 B1 virial masses for ~750k quasars: mirror of Wu and Shen 2022, else Shen 2011 / Rakshit 2020; kill: unreachable -> T1 "undecided"
|      2.2 B2 rest of Kormendy and Ho, Bentz and Katz, SDSS-RM H-alpha, Shen 2024
|      2.3 B3 X-ray-binary dynamical masses (BlackCAT), more Gaia black holes
|      2.4 B4 positional cross-match 2 arcsec; close gate C1-e (>= 50 measured quasar masses)
|    branch iter-5-g0
|      2.5 C1 three-energy cold sphere: Jupiter radius and Chandrasekhar limit within factor 2, no fit; null: no electron term
|      2.6 C2 RAR fit to SPARC reproduces g-dagger; planted-signal positive control; kill: failure stops T2 and RAR
+-- WAVE 3 tests
|    3.1 D T2 cold bodies (iter-6-t2; needs C): exoplanets, brown dwarfs, Gaia white dwarfs; split stated before the run; null: random radius, same selection
|    3.2 E T1 King cutoff (iter-7-t1; needs B1 and own reading of King 2016): kill = securely measured luminous hole above 2.7e11 Msun; "undecided" allowed; follows lead L-1, closed 2026-12-16 as an error of the luminosity conversion (`docs/hypothesis.md` 10.10)
+-- WAVE 4 description and timeline, in parallel
|    4.1 F T3 fuel axis (iter-8-fuel): Eddington ratio quasars -> Seyferts -> LINERs -> Sgr A* -> wandering -> lone stellar; Bondi-Hoyle recomputed
|    4.2 G timeline (iter-9-timeline): timeline.csv + figure 1e-43 s to 1e100 yr, MEASURED / DERIVED / HYPOTHESIS, read level per row,
|         column horizon density / Planck density (physics.horizon_density_over_planck)
+-- WAVE 5 atlas and synthesis
     5.1 H atlas (iter-10-atlas; needs D, F): planets, brown dwarfs, white dwarfs, neutron stars, galaxies; mass-radius and ternary figures
     5.2 I synthesis (iter-11-synthesis): H_A..H_D decided or "undecided" with the reason; final report
```

Dependencies: 1 -> (2.1-2.4 parallel with 2.5-2.6) -> 3.1 (after C), 3.2 (after B1) -> 4.1, 4.2 -> 5.1 -> 5.2.

Stop rule: when only owner decisions remain, or a step needs data this machine cannot reach (then recorded in `negatives.md` and the owner is asked for a mirror).

**Open after 2026-12-16 (`docs/hypothesis.md` 10.6 to 10.10).** (a) Derive the factor 3 in `physics.lbol_from_mi_z2` from Richards et al. 2006; the match with log10 3 is empirical so far. (b) The seven candidates with a normal line (10.8) need independent masses from near-infrared spectra.
