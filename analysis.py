"""Load and count the 1.usa.gov click log (example.txt, one JSON object per line)."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).with_name("example.txt")

NAMES = {"a": "agent", "c": "country", "tz": "timezone", "gr": "region", "cy": "city",
         "r": "referrer", "u": "url", "t": "time", "ll": "lat_lon", "nk": "returning"}

# User agents in this log that are programs, not people using a browser.
AUTOMATED = r"^(?:GoogleMaps/RochesterNY|TEST_INTERNET_AGENT|GoogleProducer)"


def load(path=DATA):
    """Return one row per click, with readable column names.

    The log mixes clicks with "heartbeat" records that only say the feed is
    alive. Those have no click fields, so they are dropped.
    """
    with open(path, encoding="utf-8") as f:
        records = [json.loads(line) for line in f if line.strip()]
    clicks = pd.DataFrame([r for r in records if "_heartbeat_" not in r])
    clicks = clicks[list(NAMES)].rename(columns=NAMES)
    clicks["time"] = pd.to_datetime(clicks["time"], unit="s", utc=True)
    clicks["timezone"] = clicks["timezone"].replace("", "Unknown")
    clicks["site"] = clicks["url"].str.extract(r"//([^/]+)", expand=False).str.lower()
    clicks["os"] = np.where(clicks["agent"].str.contains("Windows"), "Windows", "Not Windows")
    clicks["automated"] = clicks["agent"].str.contains(AUTOMATED)
    return clicks


def top_timezones(clicks, n=10):
    """The n timezones with the most clicks. Clicks with no timezone are "Unknown"."""
    return clicks["timezone"].value_counts().head(n)


def os_by_timezone(clicks, n=10):
    """Windows and non-Windows clicks in the n busiest timezones, busiest first."""
    counts = pd.crosstab(clicks["timezone"], clicks["os"])
    return counts.loc[top_timezones(clicks, n).index]


def shares(counts):
    """Turn each row of counts into shares that add up to 1."""
    return counts.div(counts.sum(axis=1), axis=0)
