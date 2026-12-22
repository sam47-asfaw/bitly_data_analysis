"""Write demo/data.js, the clicks behind demo/index.html.

Coordinates are rounded to 0.1 degree, about 10 km.
"""
import json
from pathlib import Path

import pandas as pd

import analysis


def main():
    clicks = analysis.load()
    start = clicks["time"].min().floor("min")
    minute = ((clicks["time"] - start).dt.total_seconds() // 60).astype(int)
    zones, zone_names = pd.factorize(clicks["timezone"])
    sites, site_names = pd.factorize(clicks["site"])
    rows = []
    for i, (point, os, automated) in enumerate(zip(clicks["lat_lon"], clicks["os"], clicks["automated"])):
        lat, lon = (round(point[0], 1), round(point[1], 1)) if isinstance(point, list) else (None, None)
        rows.append([int(minute.iloc[i]), int(zones[i]), int(sites[i]),
                     int(os == "Windows"), int(automated), lat, lon])
    data = {"start": start.isoformat(), "zones": list(zone_names), "sites": list(site_names), "clicks": rows}
    out = Path(__file__).parent / "demo" / "data.js"
    out.write_text("const DATA = " + json.dumps(data, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"Wrote {len(rows):,} clicks to {out}")


if __name__ == "__main__":
    main()
