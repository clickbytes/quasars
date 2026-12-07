"""Download GWOSC allevents JSON and write one row per component black hole and one per remnant (where given).
Usage: python scripts/fetch_gwosc.py OUTDIR"""
import csv, hashlib, json, sys, urllib.request
from pathlib import Path
out = Path(sys.argv[1]); raw = out / "raw"; raw.mkdir(parents=True, exist_ok=True)
b = urllib.request.urlopen(urllib.request.Request("https://gwosc.org/eventapi/json/allevents/", headers={"User-Agent": "research-client"}), timeout=120).read()
(raw / "allevents.json").write_bytes(b)
ev = json.loads(b)["events"]
rows = []
for k, e in ev.items():
    for tag, key in (("m1", "mass_1_source"), ("m2", "mass_2_source"), ("remnant", "final_mass_source")):
        if e.get(key) is None: continue
        rows.append(dict(event=e["commonName"], version=e.get("version"), catalog=e.get("catalog.shortName"), component=tag, mass_msun=e[key],
                         mass_lo=e[key] + (e.get(key + "_lower") or 0), mass_hi=e[key] + (e.get(key + "_upper") or 0),
                         dl_mpc=e.get("luminosity_distance"), snr=e.get("network_matched_filter_snr"), gps=e.get("GPS")))
with open(out / "gwosc_components.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(ev), "events,", len(rows), "rows; sha256", hashlib.sha256(b).hexdigest())
