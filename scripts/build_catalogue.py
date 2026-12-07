"""Build catalogue/catalogue.csv (objects with measured or estimated mass) and the quasar summary from downloaded sources.
Run after: fetch_gwosc.py data/gwosc ; fetch_kh13.py data/kormendy_ho_2013 ; DR16Q_v4.fits in data/sdss_dr16q/raw (see data README).
Output: catalogue/catalogue.csv, catalogue/quasars_dr16q_summary.csv, data/derived/quasars_dr16q_floor.csv.gz (git-ignored)."""
import sys, numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from quasars import physics as p

rows = []
def add(**k):
    # BC for L_bol of RM quasars is memory-level (see below)
    k.setdefault("anchor", False); k.setdefault("flag", ""); rows.append(k)

# 1. gravitational waves (GWOSC) -- source-frame masses; dedupe events by commonName, newest version
g = pd.read_csv(ROOT / "data/gwosc/gwosc_components.csv")
g = g.sort_values(["event", "version"]).drop_duplicates(["event", "component"], keep="last")
for r in g.itertuples():
    flag = "mass<3 Msun: neutron star possible" if r.mass_msun < 3 else ""
    add(name=f"{r.event}:{r.component}", cls="stellar_bh", subclass="gw_remnant" if r.component == "remnant" else "gw_component",
        mass_msun=r.mass_msun, mass_lo=r.mass_lo, mass_hi=r.mass_hi, mass_method="gw", dist_mpc=r.dl_mpc, source_id="gwosc_allevents",
        read_level="D", flag=flag)

# 2. dynamical SMBH masses, Kormendy and Ho 2013 table 2 (ellipticals)
k = pd.read_csv(ROOT / "data/kormendy_ho_2013/kh13_dynamical.csv")
for r in k.itertuples():
    add(name=r.name.replace(" ", ""), cls="smbh", subclass="quiescent_elliptical", mass_msun=r.mass_msun, mass_lo=r.mass_lo, mass_hi=r.mass_hi,
        mass_method="dynamical", source_id="kormendy_ho_2013_t2", read_level="D")


# 2b. SDSS-RM reverberation masses, Grier et al. 2017 (arXiv:1711.03114) Hbeta table; L_bol = 9.26 * lambda L_5100 (memory: Shen et al. 2011 / Richards 2006)
rm = pd.read_csv(ROOT / "data/sdssrm_grier2017/sdssrm_hbeta.csv")
for r in rm.itertuples():
    lb = 9.26 * 10 ** r.log_lamL5100_erg_s * 1e-7 if r.log_lamL5100_erg_s == r.log_lamL5100_erg_s else np.nan
    add(name="SDSS" + r.sdss_name, cls="quasar", subclass="sdss_rm", mass_msun=r.mass_msun, mass_lo=r.mass_lo, mass_hi=r.mass_hi, mass_method="reverberation",
        ra=r.ra, dec=r.dec, z=r.z, lbol_w=lb, mass_se_msun=10 ** r.log_mbh_se_msun if r.log_mbh_se_msun == r.log_mbh_se_msun else np.nan,
        source_id="grier2017_sdssrm_hbeta", read_level="D")

# 3. anchors typed from memory (read level: memory; never decide a gate). value, lo, hi, method, subclass, class
A = [("SgrA*", "smbh", "galactic_centre", 4.3e6, 4.2e6, 4.4e6, "dynamical", "GRAVITY stellar orbits (memory)"),
     ("M31", "smbh", "quiescent_spiral", 1.4e8, 1.1e8, 2.3e8, "dynamical", "Bender 2005 (memory)"),
     ("Holm15A", "smbh", "brightest_cluster_galaxy", 4.0e10, 3.2e10, 4.8e10, "dynamical", "Mehrgan 2019 (memory)"),
     ("NGC4889", "smbh", "brightest_cluster_galaxy", 2.1e10, 0.6e10, 3.7e10, "dynamical", "McConnell 2011 (memory; ranges loose)"),
     ("TON618", "quasar", "hyperluminous", 4.0e10, 1.0e10, 6.6e10, "single_epoch_virial", "virial, large scatter (memory)"),
     ("CygX-1", "stellar_bh", "xrb_dynamical", 21.2, 19.0, 23.4, "xray_binary_dynamical", "Miller-Jones 2021 (memory)"),
     ("GaiaBH1", "stellar_bh", "dormant_astrometric", 9.62, 9.0, 10.2, "astrometric_orbit", "El-Badry 2023 (memory)"),
     ("GaiaBH2", "stellar_bh", "dormant_astrometric", 8.94, 8.5, 9.4, "astrometric_orbit", "El-Badry 2023 (memory)"),
     ("GaiaBH3", "stellar_bh", "dormant_astrometric", 32.7, 31.0, 34.0, "astrometric_orbit", "Gaia Collab. 2024 (memory)"),
     ("OGLE-2011-BLG-0462", "stellar_bh", "isolated_microlensing", 7.1, 6.3, 8.0, "microlensing", "Sahu 2022 (memory); Lam 2022 gives lower mass: disputed"),
     ("M87", "smbh", "eht_shadow", 6.5e9, 5.8e9, 7.2e9, "dynamical", "EHT 2019 (memory)")]
for n, cl, sub, m, lo, hi, meth, note in A:
    add(name=n, cls=cl, subclass=sub, mass_msun=m, mass_lo=lo, mass_hi=hi, mass_method=meth, source_id="anchor_typed", read_level="memory", anchor=True, flag=note)

cat = pd.DataFrame(rows)
cat["log_mass"] = np.log10(cat.mass_msun)
cat["l_edd_w"] = p.l_edd(cat.mass_msun)
cat["log_lambda_edd"] = np.log10(cat.lbol_w / cat.l_edd_w)
cat["r_s_m"] = p.r_schwarzschild(cat.mass_msun)
cat["t_hawking_k"] = p.hawking_temperature(cat.mass_msun)
lo, hi = {"stellar_bh": (1, 150), "smbh": (1e4, 1e12), "quasar": (1e4, 1e12)}, None
def rng(r):
    a, b = lo[r.cls]; return "" if a <= r.mass_msun <= b else "mass out of class range"
cat["flag"] = cat.apply(lambda r: "; ".join(x for x in (r.flag, rng(r)) if x), axis=1)
cols = ["name", "cls", "subclass", "mass_msun", "mass_lo", "mass_hi", "log_mass", "mass_method", "l_edd_w", "r_s_m", "t_hawking_k", "dist_mpc", "ra", "dec", "z", "lbol_w", "log_lambda_edd", "mass_se_msun", "source_id", "read_level", "anchor", "flag"]
(ROOT / "catalogue").mkdir(exist_ok=True)
cat[cols].to_csv(ROOT / "catalogue/catalogue.csv", index=False, float_format="%.6g")
print(cat.groupby(["cls", "mass_method"]).size())

# 4. DR16Q quasars: Eddington floor from L_bol(M_i). NOT a measured mass.
from astropy.io import fits
d = fits.open(ROOT / "data/sdss_dr16q/raw/DR16Q_v4.fits", memmap=True)[1].data
f = lambda n: np.asarray(d[n]).astype(np.float64)   # FITS is big-endian; pandas needs native
q = pd.DataFrame({"name": np.char.strip(d["SDSS_NAME"].astype(str)), "ra": f("RA"), "dec": f("DEC"), "z": f("Z"), "m_i": f("M_I"), "is_qso": f("IS_QSO_FINAL")})
q = q[(q.is_qso >= 1) & (q.m_i < -15) & (q.m_i > -35) & (q.z > 0)].copy()   # M_I of 1 or 2 means bad/missing (datamodel)
q["lbol_w"] = p.lbol_from_mi_z2(q.m_i)
q["log_mfloor"] = np.log10(p.mass_floor_from_lbol(q.lbol_w))
(ROOT / "data/derived").mkdir(parents=True, exist_ok=True)
q.to_csv(ROOT / "data/derived/quasars_dr16q_floor.csv.gz", index=False, float_format="%.5g")
bins = np.arange(7.0, 11.01, 0.25)
h = pd.cut(q.log_mfloor, bins).value_counts().sort_index()
pd.DataFrame({"log_mfloor_lo": bins[:-1], "log_mfloor_hi": bins[1:], "n": h.values}).to_csv(ROOT / "catalogue/quasars_dr16q_summary.csv", index=False)
print(len(q), "quasars; max log floor", q.log_mfloor.max(), "; floor above King abs. max:", (q.log_mfloor > np.log10(p.KING_ABSOLUTE_MAX_MSUN)).sum())
print(q.sort_values("log_mfloor", ascending=False).head(5)[["name", "z", "m_i", "log_mfloor"]])
