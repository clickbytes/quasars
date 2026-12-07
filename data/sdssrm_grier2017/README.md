# SDSS-RM reverberation masses (Grier et al. 2017, H-beta table)

- Source: arXiv:1711.03114 (title checked 2026-12-07: "The SDSS Reverberation Mapping Project: H-alpha and H-beta Reverberation Measurements From First-year Spectroscopy and Photometry"); LaTeX source https://arxiv.org/e-print/1711.03114; script `scripts/fetch_sdssrm.py data/sdssrm_grier2017`
- Raw tarball (git-ignored) SHA256 4c106a70175b340f2eb5a1b788ce7187253d4aac9c47d812dcd9b92f169f44be
- Licence: authors' paper; only parsed numbers kept, with citation. Read level D.
- Content: 44 quasars with an H-beta lag and M_BH (in 1e7 Msun with +/- errors), plus RA, Dec, z, log lambda L5100 (AGN) and the single-epoch log M_BH,SE from the paper's sample table. The H-alpha table is not parsed.
- Selection: the SDSS-RM field (one 7 deg2 field), magnitude limited, only objects with significant lags (lag detection favours short lags and so biases the sample).
