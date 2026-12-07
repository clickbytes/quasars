# Hypothesis: are quasars the final stage of a black hole's life?

Registered 2026-12-07, before the tests below were run. Owner's question (Polish chat, translated): *what is the relation between quasars and black holes; can quasars be the final stage of the life of black holes?*

## 1. The word "final" has three readings

| reading | claim | what it predicts |
|---|---|---|
| R1 end of existence | the quasar phase is the end of the black hole | the quasar phase lasts a large fraction of the hole's life |
| R2 last luminous stage (**H_A**) | after the quasar phase the hole is permanently dark and never shines as an active nucleus again | no reactivation of a dormant supermassive hole is ever seen |
| R3 end of the growth phase (**H_B**) | the quasar is a phase set by fuel: luminous while fed, dark when starved, able to relight; above a maximum mass no luminous disc forms at all | dormant holes can reactivate; luminous holes stop at a maximum mass |

Null **H0**: nothing orders the states of a black hole (quasar, Seyfert, LINER, dormant) along one engine-plus-fuel axis; they are different kinds of object.

## 2. What the constants already say about R1 (DERIVED; own computation, tested in `tests/test_physics.py`)

The end of a black hole is Hawking evaporation. Lifetime 2.1e67 yr (1 Msun), 1.3e87 yr (4e6 Msun), 2.1e94 yr (1e9 Msun). The quasar phase of a 1e9 Msun hole lasts of order the Salpeter e-folding time, 5.0e7 yr at lambda_Edd = 1, eps = 0.1, or a few times that: a fraction of order 1e-87 of its life. So R1 is excluded by orders of magnitude, whatever the astrophysics. The quasar phase is not the end of a black hole; at most it is a stage in its history.

## 3. Predictions and kill conditions for R2 versus R3

| id | test | H_A (R2) says | H_B (R3) says | status |
|---|---|---|---|---|
| P1 | reactivation: do dormant supermassive holes ever light up again (tidal disruption flares in quiescent galaxies, changing-look nuclei, light echoes of past activity in the Galactic centre)? | never | yes | literature, L2; **kill H_A on one secure case**. Read level of the examples I know: memory, to be verified |
| P2 | Soltan argument: is the mass in local holes equal to the integrated quasar light divided by the radiative efficiency? | not distinguishing | not distinguishing | literature, L2. A match means quasars are an **early** stage of most massive holes, not their end |
| P3 | maximum mass (T1): is the luminous-hole mass distribution cut off at or below King's M_max, with no luminous hole above 2.7e11 Msun? | not distinguishing | predicts the cutoff | iteration 6; needs virial-mass catalogue |
| P4 | one Eddington-ratio axis (T3): do quasars, Seyferts, LINERs, Sgr A* and lone stellar holes line up on one fuel axis? | no single axis needed | one axis | iteration 7; descriptive. Partial look in iteration 2 (iter-2 report) |
| P5 | number of dark relics: are there far more massive dark holes now than quasars at their peak? | yes | yes | literature, L2 (Soltan numbers) |

H_A and H_B differ only through P1 (and an argument from P2). P3 to P5 do not tell them apart; they test whether the quasar is a phase of a longer story at all.

## 4. Prior, stated honestly

From what I know without having re-read it (read level memory): tidal-disruption flares in otherwise quiescent galaxies and changing-look quasars are well documented, and the Galactic centre shows X-ray reflection nebulae read as echoes of past activity. If those readings hold, H_A is already excluded in the literature and the answer to the owner's question is: **no, not the final stage; a growth-and-fuelling phase through which most massive holes pass, followed by dormancy that can end**. This is a prior from memory and decides nothing. Iteration 3 (literature, P1 first) must verify it with citations and DOIs checked in Crossref.

## 5. What would change my mind

A secure case of a luminous hole above 2.7e11 Msun (kills the King-type cutoff); no securely documented reactivation after a thorough literature pass (keeps H_A alive); a quasar-phase fraction of a hole's life that is not tiny (impossible by section 2 unless the hole is a primordial one near evaporation).

## 6. Limits
Section 2 uses Hawking lifetimes with no greybody factors and no accretion of the CMB; they are order-of-magnitude. A quasar phase could recur many times; the sum of all active time is still some 1e-80 of the lifetime. King's formula is memory-level; no gate may use it until its equation numbers are read.
