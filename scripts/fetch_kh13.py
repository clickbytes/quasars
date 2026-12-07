"""Download the arXiv source of Kormendy and Ho 2013 (arXiv:1304.7762) and parse every table row that has a
dynamical black-hole mass with a (low-high) range in the form  m(lo-hi) x 10^e.
Usage: python scripts/fetch_kh13.py OUTDIR   (raw source is kept in OUTDIR/raw, which is git-ignored)
"""
import io, re, sys, tarfile, hashlib, urllib.request, csv
from pathlib import Path

out = Path(sys.argv[1]); raw = out / "raw"; raw.mkdir(parents=True, exist_ok=True)
data = urllib.request.urlopen(urllib.request.Request("https://arxiv.org/e-print/1304.7762", headers={"User-Agent": "research-client"}), timeout=120).read()
(raw / "1304.7762.tgz").write_bytes(data)
sha = hashlib.sha256(data).hexdigest()
tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
M = re.compile(r"([\d.]+)\(\s*([\d.]+)\s*-\s*(?:\\0)*\s*([\d.]+)\s*\)\s*\\times\s*10\^\{?(\d+)")
rows = []
for m in tf.getmembers():
    if not m.name.endswith(".tex"): continue
    for ln in tf.extractfile(m).read().decode("latin-1").splitlines():
        if not ln.startswith("&") or "\\times" not in ln: continue
        ln = ln.replace("\\0", "").replace("{\\ts}", " ")
        ln = re.sub(r"\\[yxg]\b", "", ln)
        cells = [c.strip() for c in ln.split("&")]
        if len(cells) < 12: continue
        mm = None
        for c in cells:
            if "\\times" in c:
                mm = M.search(c.replace(" ", ""))
                if mm: break
        if not mm: continue
        mant, lo, hi, e = mm.groups()
        name = re.sub(r"\\[a-z]+|\s+", " ", cells[1]).strip()
        rows.append(dict(name=name, file=m.name, mass_msun=float(mant) * 10 ** int(e),
                         mass_lo=float(lo) * 10 ** int(e), mass_hi=float(hi) * 10 ** int(e)))
with open(out / "kh13_dynamical.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), "rows; source sha256", sha)
