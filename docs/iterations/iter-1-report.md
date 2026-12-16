# Iteration 1 report (2026-12-07): census C1

Plan: [`iter-1.md`](iter-1.md) / [`../plan.md`](../plan.md) (gates written before the run, commit d8ae81f). Output: `experiments/2026-12-07-iter1/output-gates.txt`. Probe 1. Described, not a physics test.

## What was assembled (catalogue v0.1, 977 rows plus 748,718 quasar floors)

| class | rows | method | source | read level |
|---|---|---|---|---|
| stellar holes from gravitational waves | 877 rows (594 pre-merger components, 283 remnants; remnants descend from components, so these are not 877 independent objects; 8 rows below 3 Msun flagged as possible neutron stars) | gw | GWOSC allevents | D |
| stellar holes, other | 5 (Cyg X-1, Gaia BH1-3, OGLE-2011-BLG-0462 flagged disputed) | various | typed | memory |
| supermassive holes, dynamical | 45 ellipticals + 5 typed anchors = 50 | dynamical | Kormendy and Ho 2013 table 2; anchors | D; memory |
| quasars with measured mass | 44 | reverberation (H-beta) | Grier et al. 2017 | D |
| quasars, TON 618 | 1 | virial, large scatter | typed | memory |
| quasars, bulk | 748,718 (floor on mass only) | L_bol at lambda_Edd = 1 | SDSS DR16Q v4 | D (M_I); memory (bolometric correction) |

## Gates

| gate | result |
|---|---|
| C1-a provenance | PASS (0 missing fields in 977 rows) |
| C1-b recomputation | PASS (L_Edd agrees to 5e-6, the rounding of the stored column); 2 rows flagged out of class range: remnants of GW190426_190642 (173 Msun) and GW231123_135430 (222 Msun) |
| C1-c duplicates | PASS as written, weak: 2 objects in two sources found by name only (no coordinates in the typed/KH13 rows); 0 conflicts above 0.5 dex |
| C1-d anchors | PASS. Real controls: M87 table 6.15e9 vs EHT anchor 6.5e9 (memory); GW150914 remnant 61.5 vs about 62 (memory); SDSS-RM reverberation vs single-epoch mass in the same table: median offset -0.30 dex, rms 0.57 dex, 25 of 44 within 0.5 dex. The Sgr A* check is circular (typed value compared with itself) and counts for nothing |
| C1-e reach | **FAIL on the strict reading** (quasar class has 45 measured masses, the gate asked for 50 per class). Met on the loose reading (748,718 quasar floors above 1e5). Not hidden: see negatives N1, N2 |

## Findings (all descriptive; selection stated)

1. Floors of DR16Q quasars: median 10^8.25 Msun; 358 quasars above 10^10; 13 above 10^10.5; **4 above King's M_max of 5e10 (memory value) and none above 2.7e11** (maximum floor 7.2e10 Msun, J003514.72+151504.1 at z = 5.1). With the floor uncertain by 0.3 to 0.4 dex, the 4 are not evidence against a cutoff; the absence above 2.7e11 is consistent with it but says nothing yet: the sample is flux limited and the floor assumes lambda_Edd = 1.
2. No measured mass in the catalogue (reverberation, dynamical, GW) exceeds 6.2e10 (Holm 15A anchor 4e10; NGC 4889 anchor 2.1e10; TON 618 typed 4e10 virial).
3. Reverberation masses are lower than single-epoch virial masses of the same objects by 0.30 dex on median in this sample (n = 44). One sample, one table: a description, not a calibration.
4. Gravitational-wave remnants reach 223 Msun (GW231123): the stellar-to-intermediate bridge is populated at the high end of this list.

## What this did not do
No Eddington-ratio axis for stellar holes and SMBH beyond SDSS-RM; no T1 run (needs a virial-mass catalogue: Wu and Shen 2022 not reachable here); no G0 model (iteration 2); DOIs not yet verified in Crossref; King's equation numbers not verified.

## Next
Iteration 2: G0. In parallel: add Bentz and Katz reverberation AGN, BlackCAT dynamical masses, other Kormendy and Ho tables; try to obtain the Wu and Shen 2022 table from a reachable host.

Correction 2026-12-16: the floors in this report were 3 times too high, see docs/hypothesis.md 10.10.
