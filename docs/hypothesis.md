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

## 7. H_C: the owner's second hypothesis (registered 2026-12-07, after iteration 2)

Owner's words (translated): *dormant black holes can flare up again, exactly so; but is it a hypothesis that there is a boundary of the singularity where a star can become a quasar and spit gas out anew?*

H_C separates into two claims that must not be mixed:

| | claim | status |
|---|---|---|
| H_C1 | a star near a dormant hole is torn apart **outside the horizon**, its gas is partly thrown out and partly accreted, and the hole lights up | the tidal-disruption mechanism (Rees 1988; Gezari 2021; ledger in [`literature.md`](literature.md)). Provisionally closed in favour of reactivation (title-verified); a star does not *become* a quasar, it is fuel for a hole that is already supermassive |
| H_C2 | matter returns **from inside the horizon or the singularity** (a boundary where collapse turns around: bounce, black-to-white-hole transition) and is the gas of a new quasar phase | in classical general relativity impossible: no signal leaves the horizon and the singularity lies in the future. Quantum-gravity proposals exist (Rovelli and Vidotto 2014; Haggard and Rovelli 2015) but those papers, as I know them, discuss other signatures (for example bursts from small primordial holes), not quasars. Read level: titles only. **Described, not gated; not testable with this repository's data until a source states an observable** (L3-c) |

Argument against H_C2 as the source of quasar light, from the data already in the catalogue (to be made quantitative in iteration 3, using Soltan 1982 and the local black-hole mass density): the Soltan argument compares the integrated quasar light with the mass now sitting in local holes and finds them consistent for a radiative efficiency of order 0.1 (memory). If so, the light is paid for by mass falling **in** (accretion), not by matter coming out. Jets and winds of quasars are launched from the disc and its magnetic field outside the horizon; the hole's own matter does not leave.

Kill/decision rule: H_C2 becomes testable only if a published model gives (a) a delay or mass scaling for the return, or (b) an observable such as ejecta composition or timing that an accretion picture cannot give. Absent that, it is recorded as an open speculation, as seed does with unfalsifiable functions (seed iteration 157).

## 8. Update after abstract reading (iteration 3, batch 2)

**P1 (gate L3-b met on abstracts).** (i) Tidal flares from nuclei with no Seyfert activity exist (Gezari 2021 review, abstract: events "probing otherwise dormant MBHs", census of 56; the 2003 follow-up abstract describes flares of 1e42 to 1e44 erg/s in galaxies without Seyfert emission); (ii) nuclei switch brightness state within years (LaMassa 2015: factor 6; Mrk 1018: Type 1.9 to 1 and back). So the kill condition "one secure reactivation case of a dark hole" is met for dormant holes **as a class**: H_A in its strong form ("a hole that is dark never shines again") is **excluded**. What remains untestable from abstracts is the fine form "a hole that was once a quasar, went dark and relit": individual histories are not known; the link is statistical and goes through Soltan (P2, not yet done). Verdict recorded: H_A excluded as stated; H_B supported.

**H_C2 (L3-c).** The Planck-star abstract places the bounce at the **end of the Hawking evaporation**; for a 1e9 Msun hole that is 2.1e94 yr (own computation, `physics.hawking_lifetime_yr`), against a universe of 1.4e10 yr, so that version cannot supply the gas of a quasar today. The observable it does state (bursts with a frequency-distance relation) concerns old **primordial** holes. The improved-fireworks abstract gives only an upper bound on the final-explosion time, m log m in Planck units; evaluating that bound for 1e9 Msun gives about 5e5 s (about 6 days, own arithmetic, `m ln m` times the Planck time), which is not a prediction (an upper bound with unknown prefactor, abstract only) and must be read in the full text before anything is made of it. Verdict recorded: H_C2 as a source of quasar fuel is **not supported and, in the Planck-star timing, excluded by timescale**; it stays an open speculation about the end of evaporation, not about quasars.

## 9. H_D: the owner's third idea, an inverse or opposite of the singularity (registered 2026-12-07)

Owner's words (translated): *perhaps the singularity can have an opposite or an inversion; I do not know; maybe that should also be a direction of our research.*

"Inverse" has four precise meanings in the literature. Each is a separate claim; none is accepted here on the strength of a title.

| id | inverse of a black-hole singularity | where it comes from (title verified in Crossref; content from memory unless stated) | what could test it |
|---|---|---|---|
| D1 | the **time reverse**: a white hole, matter emerging from a past horizon | white-hole models for high-energy astrophysics (Narlikar 1975, doi 10.1007/bf00637001); the case against: Eardley 1974, "Death of white holes in the early universe" (doi 10.1103/physrevlett.33.442), read from the title as an instability result | an ejection event with no accretion precursor; none of the numbers read yet |
| D2 | a **past singularity**: the Big Bang as the time-reverse of collapse | singularity theorems: Penrose 1965 (doi 10.1103/physrevlett.14.57), Hawking and Penrose 1970, "The singularities of gravitational collapse and cosmology" (doi 10.1098/rspa.1970.0021) | standard general relativity; it fixes the two ends of the project's title (singularity at the start, silence at the end), not a new claim |
| D3 | a **bounce**: no singularity, the collapse turns around | Planck stars and black-to-white-hole tunnelling (iteration 3; already ledgered); torsion cosmology, Poplawski 2010 (doi 10.1016/j.physletb.2010.09.056; an erratum exists, doi 10.1016/j.physletb.2011.05.047, so the corrected version must be used) | timing set by evaporation (section 8); primordial-hole bursts |
| D4 | a **new universe** behind each horizon | Smolin 1992, "Did the universe evolve?" (doi 10.1088/0264-9381/9/1/016); seed lists this as lead L2 (neutron-star mass versus about 2 Msun) | a number: the maximum neutron-star mass argument, to be read in the paper |

What the constants say now (DERIVED; `physics.horizon_density_over_planck`, tested): the mean density inside the horizon over the Planck density is 3.6e-80 for 10 Msun, 2.2e-91 for 4e6 Msun, 3.6e-96 for 1e9 Msun (it scales as M^-2; the 1e9 Msun hole has a mean density of about 18 kg per cubic metre). A quantum-gravity bounce whose onset is set by energy density (Planck-star abstract) therefore needs the very centre, not the horizon region, and for supermassive holes the ratio is the smallest of all. This does not exclude D1 to D4; it says that nothing about the quasar phase of a supermassive hole needs them.

Standing of the idea: a legitimate research direction, not a result. It fits the project's guiding picture: structure sits where a dimensionless ratio crosses 1, and the Planck-density ratio is one such ratio at the two ends of the timeline. Historical caution: white-hole models of quasars existed and the accretion picture replaced them (memory; to be checked by reading Narlikar 1975 and Eardley 1974). Kill/decision rule, as for H_C2: an inverse is taken up as a test only when a source states a number or an observable that this repository's data can contradict; otherwise it is recorded as open speculation, as seed did (iteration 157).

## 10. H_E: the owner's fourth idea, where pressure no longer holds the mass (registered 2026-12-16, before the computation)

Owner's words (translated): *I have the impression it would explain the existence of quasars: there is mass there and the tensor no longer withstands it (pressure), and the quasar is the last stage of a black hole's life.*

Precise form. An accretion disc shines only where its own pressure holds it against its self-gravity. The criterion is Toomre's: Q = c_s Omega/(pi G Sigma) > 1, a dimensionless balance ratio of the kind this repository uses (framework, ratio eta). Where Q < 1, the gas forms stars instead of a luminous disc. King 2016 (MNRAS 456, L109; arXiv:1511.08502) puts the self-gravity radius R_sg of a standard disc (his Eq. 4) against the innermost stable orbit (Eq. 5). Above M_max (Eq. 6) the whole disc would lie outside R_sg, so no luminous disc forms. Read level of King's equations: the agent's reading of the arXiv HTML (v2), 2026-12-16; his Eq. 4 is taken from Collin-Souffrin and Dumont 1990 and King and Pringle 2007, which have not been read.

**H_E.** A hole that grows past M_max, by gas swallowed whole or by mergers, can never again be a quasar. For such holes the quasar phase was the last luminous stage. The owner's "final stage" holds then, but only above a mass, and the cause is pressure failing against self-gravity, not the end of the hole. A second, independent mass scale acts on reactivation by tidal disruption (H_C1). Above the Hills mass a Sun-like star crosses the horizon before it is torn apart and gives no flare.

| id | prediction, written before the computation | kill |
|---|---|---|
| E1 | an own derivation from King's Eqs. 4 and 5 (R_sg = R_ISCO) gives his Eq. 6, exponents 7/13, 4/13, -4/13, -27/26 and a prefactor near 5e10 Msun | a mismatch in an exponent means the formula is not what it is quoted as |
| E2 | the Hills mass for the Sun (non-spinning hole, r_t = R (M/M*)^(1/3) against 2GM/c^2) is about 1e8 Msun | a value off by more than a factor 3 means the quoted scale is wrong |
| E3 | hence three regimes: below about 1e8 Msun a dormant hole relights by tidal disruption and by gas; from 1e8 to M_max by gas only; above 2.7e11 Msun never as a disc | a securely measured luminous disc above 2.7e11 Msun (T1); a tidal flare of a main-sequence star from a hole securely above its Hills mass (spin allowed) |
| E4 | on the data: the tidal-flare hosts' hole masses cut off near the Hills mass; quasar virial masses do not reach 2.7e11 Msun (lead L-1) | as E3 |

E1 and E2 are computations and are run now. E4 needs a tidal-flare host-mass catalogue and B1 (the virial masses) and is left to T1. What H_E adds to H_B is the reason for the cutoff in the owner's terms, and the separate Hills scale for reactivation.

### 10.1 Result of E1 and E2 (2026-12-16; `physics.king_mmax_derived`, `physics.hills_mass_msun`, tests in `tests/test_physics.py`)

- **E1 held.** Setting R_sg (Eq. 4) equal to R_ISCO = 5 f5 GM/c^2 (Eq. 5) and solving exactly gives M_max = 5.12e10 Msun. The exponents are 7/13, 4/13, -4/13 and -27/26, exactly those of Eq. 6. With f5 = 0.2 (maximal prograde spin; f5 is inferred from the ratio 2.7e11/5e10, King does not state it) the result is 2.72e11 Msun, King's absolute maximum. One small discrepancy: King writes R_ISCO = 7.7e13 M8 f5 cm, but 5GM/c^2 for 1e8 Msun is 7.38e13 cm, 4 % less. With his number M_max would be 4.9e10. Neither matters at the precision of the limit; the discrepancy is recorded, not resolved.
- **E2 held.** The Hills mass is 1.14e8 Msun for the Sun, 3.4e7 for a 0.3 Msun dwarf of 0.3 Rsun, and 3.6e9 for a 10 Rsun giant of 1 Msun (non-spinning, order-unity factors dropped). This is DERIVED.
- **E3 as stated** (three regimes) therefore stands as a derived statement. E4, the data test, is untouched.
- **What it says to the owner.** "The tensor no longer withstands the mass" has an exact counterpart: Toomre's Q, the ratio of the disc's pressure support to its self-gravity, falls below 1 everywhere outside the innermost stable orbit once M > M_max. Such a hole may still grow, but not as a quasar. For holes heavier than 5e10 to 2.7e11 Msun the quasar phase is the last luminous stage. For every lighter hole it is a phase that can recur (H_B, H_C1).

### 10.2 E4, tidal half: ZTF hosts against the Hills mass (2026-12-16; `tests/test_tde_hills.py`, data in `data/yao2023/`)

- **Data.** 33 hole masses of the flux-limited ZTF tidal-flare sample (Yao et al. 2023, Table 5), read at the agent-HTML level, not level D. The masses come from host scaling relations, not dynamics.
- **Result.** The largest is AT2020acka at 10^(8.23 +- 0.40). It is 0.43 sigma above our Hills mass for the Sun, 10^8.06, so no host lies securely above it. Five of the 33 lie above 10^7.5 and none above 10^8.3. Yao et al. give the same Hills mass, 1.1e8 Msun (their Eq. 6), as our own derivation. They report that the mass function drops from 10^7.4 to 10^8.2 and call it "consistent with ... direct capture of hydrogen-burning stars". They also note that AT2020acka needs a massive star (m* >= 4) or a spinning hole.
- **Standing.** The data agree with E4 but do not test it here: there is no null of our own. Without the horizon, a flux-limited sample would also hold few heavy hosts, because heavy holes are rare and the rate per galaxy falls as M^(-1/4) (Yao Eq. 20). The drop is Yao's result, not ours. The kill condition of E3, a main-sequence flare securely above its Hills mass, is not met, but scaling-relation masses with 0.3 to 0.5 dex errors could not meet it securely anyway.

### 10.3 E5 registered (2026-12-16, before the computation): what H_E asks of the four quasars of lead L-1

Four DR16Q quasars have an Eddington floor above 5e10 Msun; the largest is 7.2e10, J003514.72+151504.1 at z = 5.1. The floor assumes L = L_Edd. Under H_E a quasar shines only if its hole lies below M_max(a, lambda). The true mass is floor/lambda and M_max grows only as lambda^(-4/13), so lambda = 1 is the most permissive case. The spin enters through R_ISCO and eta. Here they are taken from the Bardeen, Press and Teukolsky ISCO formula (own computation) rather than from King's f5(a), which has not been read (King and Pringle 2006). Prediction, written before the computation: at lambda = 1 the four need prograde spin a >= 0.5 to 0.8. If the floors are lowered by their 0.3 dex bolometric uncertainty, none needs a spin above 0.5. Kill: a floor that needs a > 0.998 (the Thorne limit) at lambda = 1, from a secure mass.

#### Result of E5 (`physics.spin_needed`; floors from `data/derived/quasars_dr16q_floor.csv.gz`, built by `scripts/build_catalogue.py`)

| quasar (DR16Q) | z | Eddington floor (Msun) | spin needed at lambda = 1 | with the floor 0.3 dex lower |
|---|---|---|---|---|
| J003514.72+151504.1 | 5.108 | 7.23e10 | 0.66 | 0.02 |
| J011540.51+035643.3 | 4.189 | 5.26e10 | 0.43 | 0 |
| J143917.47+393242.8 | 4.174 | 5.14e10 | 0.41 | 0 |
| J155152.46+191104.0 | 2.850 | 5.08e10 | 0.40 | 0 |

- **Prediction partly refuted.** Three of the four need a ≈ 0.4, below the predicted 0.5. The largest needs 0.66.
- **The second half held.** With the floors 0.3 dex lower, none needs more than 0.02.
- **The self-consistent M_max.** With the spin entering through both R_ISCO and eta, M_max is 3.6e10 at a = 0, 6.6e10 at a = 0.6 and 3.1e11 at a = 0.998. King's normalisation, 5e10 at "a ~ 0.6", lies 25 % below this a = 0.6 value. The difference is recorded, not resolved; his f5(a) and eta(a) relations (King and Pringle 2006) have not been read.
- **What it says.** H_E survives lead L-1. The four floors ask only for a moderate prograde spin, or for a floor near its lower uncertainty. A virial mass well above the floor (B1) would be the real test: M = floor/lambda with lambda < 1 raises the needed spin quickly.

### 10.4 Prior work and citation (2026-12-16, after a search)

- **Citation.** A. King, *How big can a black hole grow?*, MNRAS Letters 456, L109–L112 (2016), doi 10.1093/mnrasl/slv186, arXiv:1511.08502. These details come from a search (repository records and the arXiv page); section 10 had them from memory before.
- **H_E's main claim is King's.** His abstract says (search summary): "Black holes can in principle grow their masses above M_max by non-luminous means such as mergers with other holes, but cannot become luminous accretors again." So the statement "for holes above M_max the quasar phase was the last luminous stage" is not new.
- **What section 10 adds:**
  - the reading of the owner's idea as Toomre's pressure-against-self-gravity criterion;
  - the own derivation of Eq. 6 (E1);
  - the Hills-mass scale for tidal relighting (E2, E4);
  - the spin the four L-1 quasars need (E5).
  None of these is claimed as new either; E2 is Yao et al.'s Eq. 6 as well.

### 10.5 King's spin normalisation against the relations he cites (2026-12-16; read level: agent reading of the ar5iv HTML of both papers)

**What King 2016 states**

- Eq. 5 is R_ISCO = f(a)GM/c² = 7.7 × 10¹³ M₈ f₅ cm.
- f₅ = f/5, with "f₅ ≃ 1 corresponds to prograde accretion at moderate SMBH spin rates a ≃ 0.6".
- For a = 1 "the normalization in (6) becomes 2.7 × 10¹¹ M☉".
- η and f₅(a) are taken from relations 9 and 11 of King and Pringle 2006, *Growing supermassive black holes by chaotic accretion* (arXiv:astro-ph/0609598):
  - (9) ε = 1 − [1 − 2/(3x)]^{1/2};
  - (11) a = (x^{1/2}/3)[4 − (3x − 2)^{1/2}];
  - here x is the ISCO radius in GM/c².

**What those relations give**

| Statement | From relations 9 and 11 | Ratio |
|---|---|---|
| f₅ = 1 at a ≈ 0.6 | x = 5 is a = 0.29; at a = 0.6, x = 3.83 and f₅ = 0.77 | spin off by a factor of 2 |
| 2.7 × 10¹¹ M☉ at a = 1 | x = 1, ε = 0.423; Eq. 6 gives 4.1 × 10¹¹ M☉ | 1.5 |
| 7.7 × 10¹³ cm for 5GM/c² at 10⁸ M☉ | 7.38 × 10¹³ cm | 1.043 |

- `physics.isco_kerr` inverts relation 11 exactly at a = 0.6; a test was added.
- **What the three mismatches mean.** Each is a mismatch between King's text and the relations he cites, not a fault in them. One explanation would be that f(a) and η(a) in his Figure 1 come from a source other than relations 9 and 11; this reading does not decide that.
- **Which convention §10 uses.** E5 uses relations 9 and 11 together with Eq. 6, and states its normalisation separately.
- **The conclusion of E5 does not change.** The four L-1 floors need a = 0.40 to 0.66 under relations 9 and 11. Under King's stated "a ≃ 0.6 for f₅ = 1" they would need less.
- **Not yet read.** The published PDF of either paper.

**Read level of 10.5 raised (2026-12-16, later): own reading of the arXiv PDF text.**

| Paper | PDF | SHA256 |
|---|---|---|
| King 2016 | arXiv:1511.08502v2, 5 pages | 422b3fdf8db369e30d736e89a5983409ee339e6190c0bf98d9fa862de43938ff |
| King and Pringle 2006 | arXiv:astro-ph/0609598v1, 3 pages | 248e27877773d7282b613585c6cdeff637824bb5ce644b8cc3f90d8e4d1fc0b2 |

- **The quoted passages agree with the HTML reading:** Eq. 5 with 7.7 × 10¹³ M₈f₅ cm, "f₅ ≃ 1 … a ≃ 0.6", the pointer to "relations 9 and 11 in King & Pringle, 2006", and relations (9) and (11).
- **The three mismatches of 10.5 stand.** They are now confirmed at this reading level, but not resolved.



### 10.6 Virial masses: H_E against the Wu and Shen (2022) catalogue (2026-12-16; `scripts/virial_masses.py`, `scripts/scan_virial.py`)

Prediction, written before the lookup (SIRA nodes A150, A149, A148): at least three of the four L-1 quasars have a virial mass in the catalogue; if the masses lie 0.3 dex or more below the Eddington floors the needed spin is at most 0.02; kill: a virial mass above the a = 1 limit.

Data: `dr16q_prop_May01_2024.fits.gz`, 1,326.6 MB, SHA256 97b3b5ec3a7cdd598cf5745540ce0ce36bdc0b0b0b34a67696d59d9f81b287fa, from quasar.astro.illinois.edu/paper_data/DR16Q/ (the repository README names the address; read level D for the table; not committed). 750,414 rows, of which 745,962 have a virial mass (LOGMBH > 5, error between 0 and 5).

**The four L-1 quasars (the catalogue's L_bol and masses, M_max from `physics.king_mmax_spin`).**

| quasar | z_sys | log L_bol | floor from this L_bol | log M (line) | lambda | spin needed at its own lambda |
|---|---|---|---|---|---|---|
| J003514.72+151504.1 | 5.19 | 48.37 | 1.9e10 | 11.25 +- 0.16 (C IV) | 0.104 | 0.77 (0.96 at lambda = 1) |
| J155152.46+191104.0 | 2.85 | 48.20 | 1.3e10 | 10.47 +- 0.11 (C IV) | 0.43 | 0 |
| J011540.51+035643.3 | 4.19 | 48.27 | 1.5e10 | none | | floor needs 0 |
| J143917.47+393242.8 | 4.26 | 48.46 | 2.3e10 | none | | floor needs 0 |

**The prediction was partly refuted.** Only two of the four have a virial mass (both C IV); the other two have a luminosity but no mass in the catalogue (their line was not usable). The "0.02" half is moot: the catalogue's L_bol is 0.35 to 0.60 dex below the L_bol behind the E5 floors (7.2e10 became 1.9e10, 5.3e10 became 1.5e10, 5.1e10 became 2.3e10, 5.1e10 became 1.3e10), and all four floors are then below M_max(a = 0, lambda = 1) = 3.6e10, so none needs any spin. The L-1 "anomaly" depends on the bolometric correction: it does not survive a change of L_bol of the size the E5 table already allowed (0.3 dex) plus a little more. Which L_bol is right is not decided here (the E5 floors used a different, M_I-based, luminosity; the catalogue's uses the 3000 A continuum).

**The whole catalogue (screen).** With lambda = L_bol / (1.26e38 M) capped at 1 and M_max(a, lambda): 20 of 745,962 quasars have a virial mass above M_max(a = 0, own lambda), so they would need a prograde spin; **none lies above M_max(a = 0.998, own lambda)**, and none is above the lambda = 1 limit of 3.1e11 (the largest log M in the catalogue is below 11.5). H_E is therefore not refuted by the virial masses, and the kill condition did not trigger. Seventeen of the twenty are C IV masses, three are Mg II; the largest needed spin is 0.85 (J223528.60+181635.5, z = 4.32, log M = 11.47 +- 0.30, C IV, lambda = 0.04), then J003514.72+151504.1 at 0.77.

**What this does and does not say.**
- It does not test H_E: single-epoch virial masses scatter by about 0.4 dex (more for C IV at high z), so the high tail is biased upward; 20 objects above M_max(a = 0) are expected from scatter alone if the true masses sit at or below it. The screen can refute H_E only if a mass lies above a = 0.998 by more than its scatter; none does.
- It does give H_E something to say: if the true masses of the 20 are as listed, they are the ones that need a prograde spin of 0.1 to 0.85, a number the spin of a quasar at that mass can be asked about. The three Mg II cases (J220445.27+003141.8 at 0.47, J084044.41+363327.8 at 0.24, J160827.08+075811.5 at 0.16, the last with a zero-valued error in the catalogue) are the ones with the more reliable line.
- Caveats: the catalogue's "error" columns can be zero (placeholder), so they are not used; the 1.26e38 convention for the Eddington luminosity matches the E5 floors; L_bol for z < 0.7 has a known flaw (the catalogue README, May 2025), which does not affect these z > 1 objects.

### 10.7 Does scatter alone produce the tail? (2026-12-16; `scripts/bias_model.py`; SIRA node A168)

Prediction, written before the model: scatter of 0.4 dex alone produces at least as many masses above M_max(a = 0) as the 20 observed, so the screen of 10.6 has no power to see spin; kill: scatter alone produces fewer than 5.

**Result, the prediction failed in the Gaussian model, and then the model failed.** With a Gaussian true mass distribution truncated at the H_E limit (per bin of L_bol, width 0.25 dex; 16 of the 20 lie in bins with 200 or more objects) and Gaussian measurement scatter, the expected number above M_max(a = 0, own lambda) is 0.8 for sigma = 0.4 dex and 0.4 for 0.3 dex, against 16 observed. So under that model the kill condition triggers: the tail is not Gaussian scatter. But the model does not describe the data: at fixed L_bol, the upper tail of the catalogue's masses is 10 to 200 times heavier than Gaussian, for both lines. Counts above the mean + 4 robust sigma (robust sigma from the 16th and 84th percentiles): C IV, log L_bol 47.25 to 47.5, 15 observed against 0.07 expected; Mg II, 46.5 to 46.75, 16 against 0.4; C IV, 46.5, 27 against 1.3. Such tails are what outlying line-width fits and contaminated spectra produce (not checked here), as well as real massive holes.

**What it says.** The 20 are not shown to be real, and not shown to be artefacts. The verdict on 10.6 stands: H_E is not refuted; the high-mass tail needs a better mass for each object (SIRA A169, and the quality-assurance plots of the catalogue authors for the four most demanding cases). The Gaussian model should not be reused for this question. Read level: the model is my own; the heavy-tail counts are computed on the catalogue (level D).

### 10.8 The 20 candidates have no measurable broad line in half the cases (2026-12-16; `scripts/line_check.py`, results in `catalogue/line_check_2026-12-16.csv`; SIRA node A170)

**How this was done, in order.** First I plotted the SDSS spectra of three of the 20 (J003514.72+151504.1, J223528.60+181635.5, J220445.27+003141.8) and saw no conspicuous broad line at the catalogue redshift (a smooth continuum, 70 dpi plot, looked at by eye). The test below was designed after that look. Its threshold (an equivalent width below 10 A counts as "no measurable line") was fixed after I had seen the candidate numbers and before I saw the control numbers. The three first spectra are therefore exploratory; the 20 and the controls are the test.

**Method.** For each of the 20 objects of section 10.6 and for 12 random controls per line (C IV, Mg II; same z range, valid mass, fixed seed), the SDSS DR16 lite spectrum was downloaded (SHA256 prefixes in the table) and the rest-frame equivalent width of the line that gave the mass was measured over 1500 to 1600 A (C IV) or 2700 to 2900 A (Mg II) against a straight line through two continuum windows.

**Result.** Of 18 candidates with a measurement (two have no coverage of the continuum windows; J003514.72+151504.1 is one, and its spectrum is flat to the end of the coverage), **9 have an equivalent width below 10 A** (some negative); of the 24 controls none (C IV controls 15 to 173 A, median about 50; Mg II 17 to 192 A, median about 44). Fisher's exact test for 9 of 18 against 0 of 24 gives p of order 1e-4 (computed by hand from the counts; not re-run). The candidates with a large width (133 and 123 A) have a continuum fit I do not trust (not inspected).

**What it says.** A catalogue mass from a line that is not there is not a mass: half of the 20 "massive holes" come from featureless spectra (BL Lac type or weak-line quasars) or from failed fits. That fits the heavy tail of 10.7. The surviving candidates, with a line of normal strength, are: J133529.45+410125.9, J144420.79+380000.5, J154340.37+341744.4, J160827.08+075811.5, J161701.17+163615.7, J162623.38+484136.4 and J220445.27+003141.8 (equivalent width 19 to 42 A). Their spin requirement in the catalogue's masses is 0.03 to 0.60 (J133529.45+410125.9 the highest). H_E stays unrefuted and without a positive sign.

**Limits.** A linear continuum, a fixed window, an equivalent width and no line fit; not a re-measurement of the mass. Controls are not matched in mass or luminosity (the Baldwin effect lowers the width at high L but not to below 10 A). Twelve controls per line. Same-agent review.

### 10.9 The repository's M_I-based L_bol is 0.50 dex above the catalogue's, for every redshift (2026-12-16; SIRA node A167; cause not found)

Prediction, written before the check (SIRA A167): the M_I-based correction was extrapolated beyond its calibrated range at z of 2.8 to 5.2, and that explains the 0.35 to 0.60 dex excess of the E5 floors; kill: the offset is the same at all redshifts.

**Result: the kill condition holds, the prediction is refuted.** For the 748,573 quasars matched by name between `data/derived/quasars_dr16q_floor.csv.gz` (L_bol from M_I with `physics.lbol_from_mi_z2`, BC = 5.15 at 2500 A) and the Wu and Shen catalogue (LOGLBOL, from the 3000 A continuum), log L_bol(M_I) minus log L_bol(catalogue) has a median of **+0.50 dex** and a spread of 0.20 dex. By redshift: z 0 to 1, +0.49; 1 to 2, +0.48; 2 to 3, +0.53; 3 to 4, +0.56; 4 to 5, +0.57 (spread 0.35); 5 to 6.5, +0.59 (n = 15). For the 200 largest floors the median is +0.54. So the excess is a near-constant scale offset of a factor of 3.2, not an artefact of the top of the distribution and not mainly an extrapolation.

**What it means.** All Eddington floors of E5 and of the summary table (`catalogue/quasars_dr16q_summary.csv`) are about 0.5 dex higher than the same quasars' floors on the catalogue's scale. The comparison of the two scales is not a verdict on which is right: they differ in the continuum used (2500 A from M_I against 3000 A from the spectrum) and in the host contamination and reddening treatment. But a constant offset of this size is larger than the 0.3 dex uncertainty written next to the BC (`physics.py` line 81), and it may point to a convention error (for example a missing factor in the absolute-magnitude conversion, or the bolometric correction applied at the wrong wavelength), which I have not found. Until the cause is found, the E5 numbers of 10.3 should be read with an extra 0.5 dex of uncertainty; they stay as recorded (history is not rewritten).

**Next.** SIRA node A171: derive L_nu(2500 A) from M_i(z = 2) following Richards et al. (2006), compare with `lbol_from_mi_z2`, and correct or explain. Same-agent check; the comparison itself is computed on the catalogue (level D).

### 10.10 The cause of the 0.50 dex offset: a factor of 3 in `lbol_from_mi_z2` (2026-12-16; SIRA node A171; empirical, not yet corrected in the code)

Prediction (A171, written before): a single identifiable cause, a factor in the absolute-magnitude conversion or the wavelength of the correction; after correcting it the median difference is within 0.15 dex.

**Result.** The catalogue's own spectral measurements separate the two candidates. (1) The bolometric correction is not the cause: the catalogue's L_bol minus its log L(3000 A) is 0.712 dex, equal to log10(5.15) = 0.712, the same correction as `BC_I_Z2`. (2) The monochromatic luminosity is: for quasars at 1.5 < z < 3 binned by M_I, the code's nu L_nu(2500 A) from M_I exceeds the catalogue's measured nu L_nu(2500 A) by 0.46 (M_I = -29), 0.45 (-28), 0.46 (-27), 0.47 (-26), 0.48 (-25) dex, i.e. by a constant factor of about 2.9; log10(3) = 0.477. The offset is constant in redshift (0.49 at z < 1, 0.57 at z of 4 to 5), as it should be for a convention of the reference redshift z = 2 (1 + z_ref = 3) rather than of the object's redshift. Dividing the code's luminosity by 3 leaves a median difference of about 0.02 dex in L_bol against the 0.50 found in 10.9.

**Read level.** The match with log10(3) is empirical; I have not derived the factor from the definition of M_i(z = 2) (Richards et al. 2006), and an earlier attempt of mine to derive it gave "no factor", so the derivation needs a careful look at the sign of the K-correction term before the code is changed.

**Consequence.** If the factor holds, every Eddington floor of E5 and of `catalogue/quasars_dr16q_summary.csv` is 3 times too high; the four L-1 floors (7.2e10, 5.3e10, 5.1e10, 5.1e10) become about 2.4e10, 1.8e10, 1.7e10, 1.7e10, below M_max(a = 0) = 3.6e10 (section 10.6 found 1.3e10 to 2.3e10 on the catalogue's scale), so **the L-1 anomaly was an error of mine and not an observation**. Section 10.3's result stays recorded (history is not rewritten) with this correction. The count of DR16Q floors above King's absolute maximum must be recomputed. Open: SIRA A172 (correct the function with a test against the catalogue's L2500, rebuild the summary table, note the change in 10.3).

**Correction applied 2026-12-16 (SIRA A172, partly).** `physics.lbol_from_mi_z2` now divides by 1 + z_ref = 3, with `tests/test_physics.py::test_lbol_from_mi_matches_catalogue_medians` (the catalogue medians at M_I = -27 and -25; the old function failed it by 0.49 dex). Not yet done: rebuild `catalogue/quasars_dr16q_summary.csv` and recount the floors above King's absolute maximum; the numbers in 10.3 and in `docs/leads.md` rows for L-1 stay as recorded and are superseded by 10.6 and 10.10.

**Table rebuilt 2026-12-16 11:48.** `scripts/build_catalogue.py` with the corrected function: 748,718 quasars; the largest Eddington floor is log M = 10.38 (2.4e10, J003514.72+151504.1), then 10.24, 10.23, 10.23 and 10.15 (J170100.60+641209.3); **no floor lies above King's absolute maximum**, and none above M_max(a = 0) = 3.6e10. The lead L-1 (four floors above 5e10) no longer exists on the corrected scale; it was produced by the factor of 3. `catalogue/quasars_dr16q_summary.csv` is regenerated; the derivation of the factor from Richards et al. (2006) is still open.


### 10.11 The factor of 3 derived: Richards et al. (2006) Eq. 4 (2026-12-16; SIRA node A175)

Prediction (A175, written before): the definition of M_i(z = 2) gives L_nu = 4 pi (10 pc)^2 f_nu(M) / (1 + z_ref), or an equivalent factor of 3, which reproduces the empirical 0.477 dex of 10.10. Kill: the derivation gives no factor and the offset has another cause.

**Derivation.** For a source at redshift z observed at frequency nu_o, the flux density is f_nu(nu_o) = (1 + z) L_nu(nu_o (1 + z)) / (4 pi D_L^2): the factor 1 + z is the compression of the emitted bandwidth. Richards et al. define M_i(z = 2) so that the K-correction vanishes at z = 2, i.e. at z = 2 the absolute magnitude is the apparent magnitude minus the distance modulus, M_i(z = 2) = m_i - 5 log10(D_L / 10 pc). With the AB definition m = -2.5 log10 f_nu - 48.60 this gives M_i(z = 2) = -2.5 log10[3 L_nu(3 nu_i) / (4 pi (10 pc)^2)] - 48.60, where 3 nu_i is rest-frame 2500 A (i band at 7625 A over 1 + 2). Hence L_nu(2500 A) = 4 pi (10 pc)^2 10^(-0.4 (M_i(z=2) + 48.60)) / 3. The factor 1 + z_ref = 3 survives because normalising the K-correction at z = 2 instead of z = 0 removes the colour term at z = 2 but keeps the bandwidth term -2.5 log10(1 + z) evaluated at z = 2. The earlier "no factor" attempt (10.10) dropped that bandwidth term, the sign issue 10.10 flagged.

**Published formula.** Richards et al. (2006, AJ 131, 2766; arXiv:astro-ph/0601434), section 5, Eq. 4: log(L_2500 / 4 pi d^2) = -0.4 [M_i(z = 2) + 48.60 + 2.5 log(1 + 2)], d = 10 pc = 3.08e19 cm, in cgs; the paper says that "the last term on the right hand side corrects for the size of the z=2 bandpass relative to a z=0 bandpass". The same section gives Eq. 1, M_i(z = 0) = M_i(z = 2) + 2.5 (1 + alpha_nu) log(1 + 2) = M_i(z = 2) + 0.596 for alpha_nu = -0.5. Read level: agent reading of the ar5iv HTML of the paper (first 100,000 of 133,610 characters, which contain section 5; the equations were quoted by the fetch tool, not checked against the journal PDF).

**Result: the prediction holds.** The corrected `physics.lbol_from_mi_z2` equals Eq. 4 times BC_I_Z2 times nu(2500 A): at M_i = -29, -27, -25 the code's L_nu(2500 A) and Eq. 4 agree to 1e-15 dex (log L_nu = 31.761, 30.961, 30.161 erg/s/Hz). The factor is log10(3) = 0.477 dex, the size of the measured 0.45 to 0.48 dex offset of 10.10. The small remaining spread (0.45 to 0.48 rather than exactly 0.477, and 0.57 at z of 4 to 5 in 10.9) is within the different continua and host treatments of the two scales and is not explained further here. The comment in `physics.lbol_from_mi_z2` now says "derived" and cites Eq. 4; the code is unchanged.

**PRIOR-ART.** The conversion is standard: it is Eq. 4 of Richards et al. (2006), used for the DR7 and DR16Q catalogues of Shen et al. (2011, ApJS 194, 45) and Wu and Shen (2022) (that use cited from memory, not read here). Nothing in this section is new; the error of 10.9 was mine, in a standard conversion.
