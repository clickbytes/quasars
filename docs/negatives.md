# negatives

Append-only.

| id | iter | what failed | why | consequence |
|---|---|---|---|---|
| N1 | 1 | Gate C1-e, strict reading: quasar class has 45 measured masses, gate asked for 50 | only the 44 SDSS-RM H-beta reverberation quasars and TON 618 were reachable | v0.1 continues with floors for the bulk; add Bentz and Katz and the H-alpha SDSS-RM table to close |
| N2 | 1 | Wu and Shen 2022 property catalogue (doi 10.3847/1538-4365/ac9ead) not obtained | CDS/VizieR (tapvizier.cds.unistra.fr) and quasar.astro.illinois.edu time out from this machine; the IOP page has no direct table link in its HTML; DR16Q_v4 itself has no mass columns | kill condition of plan C1-e partly applied: bulk quasars carry an Eddington floor, not a mass. T1 cannot be run on virial masses until this is solved (owner may know a mirror) |
| N3 | 1 | Unit test tolerance 3% too tight against task controls | the task quotes 2 significant figures (1.257e40 vs 1.3e40) | tolerance set to 5% with the reason in the test; not a tuned physics change |
| N4 | H_E, 2026-12-16 | Lead L-1: four DR16Q quasars with Eddington floors above 5e10 Msun (largest 7.2e10) | an error of the luminosity conversion: `physics.lbol_from_mi_z2` was 3 times too high (log10 3 = 0.477 dex; empirical match, derivation from Richards et al. 2006 still open); not an observation | lead L-1 closed; floors rebuilt (largest 2.4e10, none above M_max(a = 0)); see `docs/hypothesis.md` 10.10; the E5 spin result is superseded, not deleted |
| N5 | H_E, 2026-12-16 | Gaussian scatter model for the tail of the virial masses (`docs/hypothesis.md` 10.7): 0.4 to 0.8 expected above M_max(a = 0) against 16 observed | at fixed L_bol the upper tail is 10 to 200 times heavier than Gaussian, for both lines (counts above mean + 4 robust sigma) | rejected as a model of the tail, not to be reused as a null; the high-mass tail needs per-object masses; the lognormal null of iteration 4 in `docs/plan.md` needs revision |
