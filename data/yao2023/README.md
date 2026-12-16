# Yao et al. 2023, Table 5 (black-hole masses of 33 ZTF tidal-disruption hosts)

- Source: Y. Yao et al., *Tidal Disruption Event Demographics with the Zwicky Transient Facility*, arXiv:2303.06523 (v2, accepted for ApJL), Table 5 "Host Galaxy Properties", column log M_BH. Read at https://arxiv.org/html/2303.06523 on 2026-12-16.
- **Read level: the agent's reading of the HTML**, transcribed by that agent. This is not level D: no table was downloaded by script and there is no checksum. The values are as printed. Two small inconsistencies in the paper were noted by the reader: section VI.4 gives an error range of 0.1 to 0.4 dex while the table has up to 0.55, and AT2019qiz has sigma 69 +- 2 km/s in the text but 69.70 +- 2.30 in the table.
- Method column: `sigma` means the M-sigma relation of Kormendy and Ho 2013 (their Eq. 4), 19 objects. `mgal` means the authors' own M_BH to M_gal fit (Eq. 5), 14 objects. The reader inferred the column from the sigma column; the 19/14 split matches the table note.
- Selection: flux-limited and spectroscopically complete over ZTF's first three years. It is not volume-limited. Hosts are optical TDEs only.
- Licence: the paper is the authors' work; only the 33 numbers are kept here, with citation.
- Used by: `tests/test_tde_hills.py` (H_E, E4).
