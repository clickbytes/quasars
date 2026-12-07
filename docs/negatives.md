# negatives

Append-only.

| id | iter | what failed | why | consequence |
|---|---|---|---|---|
| N1 | 1 | Gate C1-e, strict reading: quasar class has 45 measured masses, gate asked for 50 | only the 44 SDSS-RM H-beta reverberation quasars and TON 618 were reachable | v0.1 continues with floors for the bulk; add Bentz and Katz and the H-alpha SDSS-RM table to close |
| N2 | 1 | Wu and Shen 2022 property catalogue (doi 10.3847/1538-4365/ac9ead) not obtained | CDS/VizieR (tapvizier.cds.unistra.fr) and quasar.astro.illinois.edu time out from this machine; the IOP page has no direct table link in its HTML; DR16Q_v4 itself has no mass columns | kill condition of plan C1-e partly applied: bulk quasars carry an Eddington floor, not a mass. T1 cannot be run on virial masses until this is solved (owner may know a mirror) |
| N3 | 1 | Unit test tolerance 3% too tight against task controls | the task quotes 2 significant figures (1.257e40 vs 1.3e40) | tolerance set to 5% with the reason in the test; not a tuned physics change |
