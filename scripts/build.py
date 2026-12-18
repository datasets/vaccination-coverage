"""Build data/vaccination-coverage.csv from the WHO GHO responses in archive/raw/.
    python3 scripts/build.py        (standard library only)

One row per vaccine, area (country, WHO region, World Bank income group or the world) and year:
WHO/UNICEF estimates of national immunization coverage (WUENIC), percent. Every record WHO publishes
is kept and values are copied unchanged; only the columns are reorganised and names added from WHO's
dimension lists. The build stops if an indicator's records have an unexpected shape, a key repeats,
or a value is outside 0-100. Records WHO publishes without a value are kept with an empty cell.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = ROOT / "archive" / "raw"
VACCINES = {  # GHO code: (short name, description)
    "VACCINECOVERAGE_DTP1": ("DTP1", "Diphtheria, tetanus and pertussis, first dose"),
    "WHS4_100": ("DTP3", "Diphtheria, tetanus and pertussis, third dose"),
    "WHS8_110": ("MCV1", "Measles-containing vaccine, first dose"),
    "MCV2": ("MCV2", "Measles-containing vaccine, second dose"),
    "WHS4_543": ("BCG", "BCG (tuberculosis)"),
    "WHS4_117": ("HepB3", "Hepatitis B, third dose"),
    "WHS4_129": ("Hib3", "Haemophilus influenzae type b, third dose"),
    "VACCINECOVERAGE_IPV1": ("IPV1", "Inactivated polio vaccine, first dose"),
    "WHS4_544": ("IPVC", "Inactivated polio vaccine, second or third dose (completed)"),
    "PCV3": ("PCV3", "Pneumococcal conjugate vaccine, final dose"),
    "ROTAC": ("RotaC", "Rotavirus vaccine, completed doses"),
    "SDGHPVRECEIVED": ("HPV", "Human papillomavirus vaccine, girls in the primary target age group (9-14)"),
    "VACCINECOVERAGE_YFV": ("YFV", "Yellow fever vaccine"),
    "VACCINECOVERAGE_MENA_C": ("MenA", "Meningococcal A conjugate vaccine"),
}
TYPES = {"COUNTRY": "country", "REGION": "WHO region", "WORLDBANKINCOMEGROUP": "income group", "GLOBAL": "world"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


names = {}
for dim in TYPES:
    for x in json.load(open(R / f"dim-{dim}.json"))["value"]:
        names[(dim, x["Code"])] = x["Title"]
rows, seen = [], set()
for code, (short, desc) in VACCINES.items():
    for x in json.load(open(R / f"{code}.json"))["value"]:
        if x["IndicatorCode"] != code or x["TimeDimType"] != "YEAR" or x["Dim1"] is not None or x["SpatialDimType"] not in TYPES:
            fail(f"{code}: unexpected record {x}")
        v = x["NumericValue"]
        if v is not None and not 0 <= v <= 100:
            fail(f"{code}: bad value {x}")
        k = (short, x["SpatialDimType"], x["SpatialDim"], x["TimeDim"])
        if k in seen:
            fail(f"repeated {k}")
        seen.add(k)
        rows.append({"vaccine": short, "area_type": TYPES[x["SpatialDimType"]], "area_code": x["SpatialDim"],
                     "area_name": names.get((x["SpatialDimType"], x["SpatialDim"]), ""), "who_region": x["ParentLocation"] or "",
                     "year": x["TimeDim"], "coverage_pct": x["Value"] if v is not None else ""})
missing = sorted({(r["area_type"], r["area_code"]) for r in rows if not r["area_name"]})
if missing:
    fail(f"no name for {missing[:5]}")
order = list(TYPES.values())
rows.sort(key=lambda r: (list(v[0] for v in VACCINES.values()).index(r["vaccine"]), order.index(r["area_type"]), r["area_name"], r["year"]))
with open(ROOT / "data" / "vaccination-coverage.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"data/vaccination-coverage.csv: {len(rows)} rows, {len({r['area_code'] for r in rows if r['area_type']=='country'})} countries, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")
