"""Build the share of people unable to keep their home adequately warm in European countries from Eurostat dataset
ilc_mdes01 (EU statistics on income and living conditions, EU-SILC), via the dissemination API:
https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/ilc_mdes01?format=SDMX-CSV
All households; total, and people below and above the poverty threshold (60% of median equivalised income).
Writes data/unable-to-keep-home-warm.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/ilc_mdes01/A.TOTAL...?format=SDMX-CSV"
GEO = {
    "EU27_2020": "European Union (27)", "AL": "Albania", "AT": "Austria", "BA": "Bosnia and Herzegovina",
    "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
    "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France", "HR": "Croatia",
    "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
    "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia",
    "SK": "Slovakia", "TR": "Türkiye", "UK": "United Kingdom", "XK": "Kosovo",
}
AGGREGATES = {"EU", "EU27_2007", "EU28", "EA", "EA18", "EA19", "EA20", "EA21"}  # older or overlapping groupings, left out
FLAGS = {"b": "break in series", "e": "estimated", "p": "provisional", "u": "low reliability", "n": "not significant"}
COLS = {"TOTAL": "total_pct", "B_60": "below_poverty_line_pct", "A_60": "above_poverty_line_pct"}


def main():
    text = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8-sig")
    vals = {}
    for r in csv.DictReader(io.StringIO(text)):
        assert r["hhcomp"] == "TOTAL" and r["unit"] == "PC" and r["rskpovth"] in COLS, r
        if r["OBS_VALUE"] == "" or r["geo"] in AGGREGATES:
            continue
        assert r["geo"] in GEO, f"new geography {r['geo']}: add it to GEO"
        assert set(r["OBS_FLAG"]) <= set(FLAGS), f"new flag {r['OBS_FLAG']}: add it to FLAGS"
        v = vals.setdefault((r["geo"], int(r["TIME_PERIOD"])), {"flags": set()})
        v[COLS[r["rskpovth"]]] = f"{float(r['OBS_VALUE']):g}"
        if r["rskpovth"] == "TOTAL":
            v["flags"] |= set(r["OBS_FLAG"])
    order = list(GEO)
    cols = list(COLS.values())
    rows = [[geo, GEO[geo], year] + [v.get(c, "") for c in cols] + ["; ".join(FLAGS[c] for c in "bepun" if c in v["flags"])]
            for (geo, year), v in sorted(vals.items(), key=lambda kv: (order.index(kv[0][0]), kv[0][1]))]
    assert len(rows) > 600 and any(r[0] == "EU27_2020" and r[2] >= 2024 for r in rows), len(rows)
    with open(ROOT / "data" / "unable-to-keep-home-warm.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo_code", "country", "year"] + cols + ["notes"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {min(r[2] for r in rows)}-{max(r[2] for r in rows)}")


if __name__ == "__main__":
    main()
