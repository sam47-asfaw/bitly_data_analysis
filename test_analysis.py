import json

import pytest

import analysis


def click(agent, tz, url="http://www.NASA.gov/a"):
    return {"a": agent, "c": "US", "tz": tz, "gr": "", "cy": "", "r": "direct", "u": url,
            "t": 1331923247, "ll": [40.0, -105.0], "nk": 0}


@pytest.fixture
def clicks(tmp_path):
    rows = [click("Mozilla/5.0 (Windows NT 6.1)", "America/Denver"),
            click("GoogleMaps/RochesterNY", "America/Denver"),
            click("Mozilla/5.0 (Macintosh)", "America/Denver"),
            click("Mozilla/5.0 (Windows NT 6.1)", ""),
            {"_heartbeat_": 1331923261}]
    path = tmp_path / "log.txt"
    path.write_text("\n".join(json.dumps(r) for r in rows))
    return analysis.load(path)


def test_heartbeats_are_dropped_and_blank_timezones_named(clicks):
    assert analysis.top_timezones(clicks).to_dict() == {"America/Denver": 3, "Unknown": 1}


def test_site_is_lowercase_host(clicks):
    assert set(clicks["site"]) == {"www.nasa.gov"}


def test_automated_agents_are_flagged(clicks):
    assert clicks["automated"].tolist() == [False, True, False, False]


def test_shares_add_up_to_one(clicks):
    counts = analysis.os_by_timezone(clicks)
    assert counts.loc["America/Denver"].to_dict() == {"Not Windows": 2, "Windows": 1}
    assert analysis.shares(counts).sum(axis=1).tolist() == [1, 1]
