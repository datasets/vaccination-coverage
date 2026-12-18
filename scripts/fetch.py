"""Download WHO/UNICEF immunization coverage estimates (WUENIC) from the WHO Global Health Observatory.
    python3 scripts/fetch.py        (standard library only)

One OData request per indicator to https://ghoapi.azureedge.net/api/<code> (no key), plus the
dimension lists that give country, region and income-group names. Writes archive/raw/*.json (not
committed; about 26 MB) and archive/sources.json (URLs, sizes, sha256, date), and archives WHO's
datasets terms page. Requests carry an identified User-Agent with a project contact.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://ghoapi.azureedge.net/api/"
INDICATORS = ["WHS8_110", "MCV2", "VACCINECOVERAGE_DTP1", "WHS4_100", "WHS4_543", "WHS4_117", "WHS4_129",
              "VACCINECOVERAGE_IPV1", "WHS4_544", "PCV3", "ROTAC", "SDGHPVRECEIVED", "VACCINECOVERAGE_YFV", "VACCINECOVERAGE_MENA_C"]
DIMS = ["COUNTRY", "REGION", "WORLDBANKINCOMEGROUP", "GLOBAL"]
TERMS = "https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(15 * attempt)


(ARCHIVE / "raw").mkdir(exist_ok=True)
files = []
targets = [(f"raw/{c}.json", API + c) for c in INDICATORS] + [(f"raw/dim-{d}.json", f"{API}DIMENSION/{d}/DimensionValues") for d in DIMS]
for name, url in targets:
    body = get(url)
    if not json.loads(body).get("value"):
        raise SystemExit(f"fetch: {url}: no values")
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    time.sleep(1)
try:
    body = get(TERMS)
    (ARCHIVE / "who-data-terms.html").write_bytes(body)
    files.append({"name": "who-data-terms.html", "url": TERMS, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
except SystemExit:
    pass  # the terms page is provenance only; keep the archived copy if it refuses a runner
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(files)} files")
