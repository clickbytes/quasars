# Changelog

- 2026-12-07 iteration 1: skeleton, framework, plan, catalogue v0.1 (977 rows + 748,718 quasar floors), figure 1, gates C1.
- 2026-12-07 iteration 2: hypothesis registered, README rewritten as a paper, figure 2, plan renumbered, repository made public.
- 2026-12-07 MIT licence added, authorship (Pawel Potepa) credited in README and CITATION.cff, at the owner's request.
- 2026-12-07 iteration 3 (first batch): literature ledger, H_C registered, P1 provisionally closed.
- 2026-12-07 plan tree registered (docs/plan-tree.md).
- 2026-12-07 iteration 3 batch 2: abstracts read; H_A (strong form) excluded; H_C2 timescale argument.
- 2026-12-07 iteration 3 batch 3: H_D registered; horizon_density_over_planck added; plan tree A6.
- 2026-12-16 H_E registered (owner's fourth idea: pressure no longer holds the mass; King limit and Hills mass), predictions E1 to E4 before the computation.
- 2026-12-16 H_E E1, E2 held: King's Eq. 6 reproduced from Eqs. 4 and 5 (5.12e10 Msun; 2.72e11 at f5 = 0.2); Hills mass 1.14e8 Msun; King's Eq. 5 number is 4 % above 5GM/c^2 (recorded). King read at the agent-HTML level.
- 2026-12-16 H_E E4 tidal half: ZTF host masses (Yao 2023 Table 5, agent-HTML read level) against the Hills mass; consistent, no own null; data/yao2023 added.
- 2026-12-16 H_E E5: Kerr ISCO and efficiency, spin_needed; the four L-1 quasars need a = 0.40 to 0.66 at lambda = 1 (prediction 0.5 to 0.8 partly refuted), none above 0.02 with floors 0.3 dex lower.
- 2026-12-16 H_E prior work: King 2016 already states that holes above M_max cannot become luminous accretors again; citation (MNRAS Letters 456, L109, doi 10.1093/mnrasl/slv186) confirmed by search.
- 2026-12-16 H_E 10.5: King 2016's "f5 = 1 at a = 0.6" and "2.7e11 at a = 1" do not follow from the King and Pringle 2006 relations he cites (a = 0.29 and 4.1e11); recorded, not resolved.
- 2026-12-16 H_E 10.5 read level raised to own reading of both arXiv PDFs (hashes recorded); the mismatches stand.

- 2026-12-16 H_E 10.6: Wu and Shen (2022) virial masses. Only two of the four L-1 quasars have a mass; with the catalogue L_bol all four floors lie below M_max(a = 0) (the L-1 anomaly depends on the bolometric correction); of 745,962 masses, 20 need spin > 0 (largest 0.85), none exceeds M_max(a = 0.998). scripts/virial_masses.py, scripts/scan_virial.py; the 1.3 GB catalogue is not committed (SHA256 recorded).

- 2026-12-16 H_E 10.7: a Gaussian scatter model expects 0.4 to 0.8 masses above M_max(a = 0) against 16 observed, but the tail at fixed L_bol is 10 to 200 times heavier than Gaussian in both C IV and Mg II, so the model is rejected and the 20 are neither shown real nor shown artefact. scripts/bias_model.py.

- 2026-12-16 H_E 10.8: 9 of the 18 measurable high-mass candidates have a line equivalent width below 10 A against 0 of 24 controls: their catalogue masses come from featureless spectra or failed fits. scripts/line_check.py, catalogue/line_check_2026-12-16.csv.

- 2026-12-16 H_E 10.9: the repository's M_I-based L_bol is +0.50 dex (spread 0.20) above the Wu and Shen catalogue L_bol for 748,573 quasars, at all redshifts; the E5 floors are on that scale; cause found in 10.10 (a factor of about 3; SIRA A171, A172).

- 2026-12-16 H_E 10.10: the 0.50 dex offset is a constant factor of about 3 in lbol_from_mi_z2 (the code's nu L_nu(2500) exceeds the catalogue's measured one by 0.45 to 0.48 dex at every M_I; the bolometric correction matches); the L-1 anomaly was my error. Code not yet corrected (SIRA A172).

- 2026-12-16 physics.lbol_from_mi_z2 corrected by 1/(1 + z_ref) = 1/3 with a test against the catalogue medians; summary table rebuild pending (SIRA A172).

- 2026-12-16 catalogue/quasars_dr16q_summary.csv rebuilt with the corrected luminosity: largest floor 2.4e10, none above King's absolute maximum; lead L-1 closed as an error of the conversion.
