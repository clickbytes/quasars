"""Download arXiv:1711.03114 (Grier et al. 2017, SDSS-RM Halpha/Hbeta reverberation) source and parse
(a) the Hbeta table "Line Width, Virial Product, and M_BH Measurements" (M_BH in 1e7 Msun, with +/- errors) and
(b) the sample table (RA, Dec, z, log lambda L5100 of the AGN, single-epoch log M_BH,SE).
Usage: python scripts/fetch_sdssrm.py OUTDIR"""
import io, re, sys, tarfile, hashlib, urllib.request, csv
from pathlib import Path
out = Path(sys.argv[1]); raw = out / "raw"; raw.mkdir(parents=True, exist_ok=True)
data = urllib.request.urlopen(urllib.request.Request("https://arxiv.org/e-print/1711.03114", headers={"User-Agent": "research-client"}), timeout=120).read()
(raw / "1711.03114.tgz").write_bytes(data)
tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
tex = tf.extractfile("sdssrm_lagspaper.tex").read().decode("latin-1").splitlines()
N = r"([-+]?[0-9.]+)"
rows = {}
i0 = next(i for i, l in enumerate(tex) if "Line Width, Virial Product, and $M_{" in l and "Hbeta" in l)
i1 = next(i for i in range(i0, len(tex)) if "enddata" in tex[i])
for l in tex[i0:i1]:
    if not l.startswith("RM "): continue
    cells = [c.strip() for c in l.split("&")]
    m = re.search(r"([0-9.]+)\^\{\+\s*([0-9.]+)\}_\{-\s*([0-9.]+)\}", cells[8])
    rm = int(cells[0].split()[1]); z = float(cells[1])
    rows[rm] = dict(rmid=rm, z=z, mass_msun=float(m.group(1)) * 1e7, mass_lo=(float(m.group(1)) - float(m.group(3))) * 1e7, mass_hi=(float(m.group(1)) + float(m.group(2))) * 1e7)
j0 = next(i for i, l in enumerate(tex) if "Quasar Sample Information" in l)
j1 = next(i for i in range(j0, len(tex)) if "enddata" in tex[i])
for l in tex[j0:j1]:
    c = [x.strip().rstrip(chr(92)).strip() for x in l.split('&')]
    if len(c) == 10 and c[0].isdigit() and int(c[0]) in rows:
        r = rows[int(c[0])]; r.update(sdss_name=c[1], ra=float(c[2]), dec=float(c[3]))
        r["log_lamL5100_erg_s"] = float(c[7]) if c[7].replace(".", "").isdigit() else ""
        r["log_mbh_se_msun"] = float(c[9]) if c[9].replace(".", "").isdigit() else ""
rows = [r for r in rows.values() if "ra" in r]
with open(out / "sdssrm_hbeta.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["rmid", "sdss_name", "ra", "dec", "z", "mass_msun", "mass_lo", "mass_hi", "log_lamL5100_erg_s", "log_mbh_se_msun"]); w.writeheader(); w.writerows(rows)
print(len(rows), "Hbeta reverberation rows; sha256", hashlib.sha256(data).hexdigest())
