#!/usr/bin/env python3
"""Download official NC + NV bulk files and rebuild data/nc.json.gz + data/nv.json.gz.
Run locally or from the GitHub Action in .github/workflows/refresh-data.yml."""
import base64, csv, gzip, io, json, urllib.request, zipfile
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (inmate-locator; personal caseload use)"}
DATA = Path(__file__).parent / "data"
DATA.mkdir(exist_ok=True)

def get(url):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=300).read()

print("Nevada...")
nv = []
text = get("https://ofdsearch.doc.nv.gov/download_offender_data/demographic.csv").decode("utf-8", "ignore")
for r in csv.DictReader(io.StringIO(text), delimiter="\t"):
    loc = r["agy_loc_id"].strip()
    if loc.startswith("INACTIVE"):
        continue
    nv.append([r["last_name"].strip(), r["first_name"].strip(), r["middle_name"].strip(),
               r["offender_id"].strip(), r["approximate_age"].strip(), loc])

print("North Carolina (about 46 MB)...")
nc = []
blob = get("https://opus.doc.state.nc.us/offenders/INMT4AA1.zip")
with zipfile.ZipFile(io.BytesIO(blob)) as z, z.open("INMT4AA1.dat") as f:
    for raw in f:
        line = raw.decode("latin-1").rstrip("\n")
        if len(line) < 512:
            continue
        status = line[146:176].strip()
        if status == "INACTIVE":
            continue
        nc.append([line[7:27].strip(), line[27:38].strip(), line[38:39].strip(),
                   line[0:7].strip(), line[106:116].strip(), status,
                   line[481:511].strip(), line[401:411].strip()])

for name, rows in [("nc", nc), ("nv", nv)]:
    raw = json.dumps(rows, separators=(",", ":")).encode()
    (DATA / f"{name}.json.gz.b64").write_bytes(base64.b64encode(gzip.compress(raw, 9)))
    print(name, len(rows), "records")
print("Done.")
