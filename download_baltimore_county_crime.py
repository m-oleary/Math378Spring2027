"""Created with AI / Claude"""
"""Download Baltimore County Public Crime Data straight from the live service."""
import csv, json, time, urllib.parse, urllib.request
from datetime import date, datetime, timedelta, timezone

# From https://opendata.baltimorecountymd.gov/datasets/5d12c0e0281e484086842f534217f608/about
ITEM = "5d12c0e0281e484086842f534217f608" 
OUT = f"Baltimore_County_crime_data-downloaded-{date.today():%Y-%m-%d}.csv"

def get(url, **params):
    body = urllib.parse.urlencode({"f": "json", **params}).encode()
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, body, timeout=90) as r:
                data = json.load(r)
            if "error" in data:
                raise RuntimeError(data["error"])
            return data
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)

def main():
    item = get(f"https://www.arcgis.com/sharing/rest/content/items/{ITEM}")
    url = item["url"].rstrip("/")
    if not url.split("/")[-1].isdigit():
        url += "/0"
    print("Service:", url)

    info = get(url)
    fields = [f["name"] for f in info["fields"]]
    dates = {f["name"] for f in info["fields"] if f["type"] == "esriFieldTypeDate"}

    ids = sorted(get(url + "/query", where="1=1", returnIdsOnly="true")["objectIds"])
    print("Records on server:", len(ids))

    size = min(info.get("maxRecordCount", 1000), 1000)
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    written = 0
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for i in range(0, len(ids), size):
            page = get(url + "/query", objectIds=",".join(map(str, ids[i:i + size])),
                       outFields="*", returnGeometry="false")
            for feature in page["features"]:
                row = feature["attributes"]
                for name in dates:
                    if row.get(name) is not None:  # milliseconds since 1970, UTC
                        row[name] = (epoch + timedelta(milliseconds=row[name])).isoformat()
                writer.writerow(row)
                written += 1
            print(f"\r{written:,} of {len(ids):,}", end="", flush=True)
    print(f"\nSaved {OUT}")
    if written != len(ids):
        print("WARNING: row count does not match server count")

if __name__ == "__main__":
    main()