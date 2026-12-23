"""The post-reveal volume split (C-012): weeks by volume, joined to the sealed tiers (synthetic)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tests.test_shadow_miss_list import revealed  # noqa: F401 (fixture)

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import shadow_volume_split  # noqa: E402


def recorded(report: Path) -> dict:
    return json.loads(report.read_text(encoding="utf-8"))


def test_every_scored_comment_lands_in_one_test_period_week(revealed):  # noqa: F811
    root, report = revealed
    result = shadow_volume_split.split(root, recorded(report))
    assert sum(w["test_comments"] for w in result["weeks"]) == 1
    groups = result["groups"]
    assert groups["above"]["test_comments"] + groups["at_or_below"]["test_comments"] == 1
    weeks = [w["week_start"] for w in result["weeks"]]
    assert weeks == sorted(weeks) and weeks[0] == "2026-08-10"


def test_a_week_at_the_median_is_at_or_below_and_one_above_it_is_above(revealed):  # noqa: F811
    root, report = revealed
    base = shadow_volume_split.split(root, recorded(report))
    busy = max(base["weeks"], key=lambda w: w["test_comments"])
    at = shadow_volume_split.split(root, recorded(report), median=busy["comments_from_others"])
    assert at["groups"]["at_or_below"]["test_comments"] == 1
    below = shadow_volume_split.split(
        root, recorded(report), median=busy["comments_from_others"] - 1
    )
    above = below["groups"]["above"]
    assert above["test_comments"] == 1 and above["weeks"] >= 1
    for condition in ("b1", "b2", "oracle"):
        group = above[condition]
        assert group["consequential_surfaced"]["of"] == 1
        assert group["collapsed"]["of"] == 1


def test_a_count_mismatch_refuses_and_writes_nothing(revealed):  # noqa: F811
    root, report = revealed
    data = recorded(report)
    data["conditions"]["b1"]["scores"]["all"]["surface_size"] += 1
    tampered = root / "tampered.json"
    tampered.write_text(json.dumps(data), encoding="utf-8")
    out = root / "out"
    code = shadow_volume_split.main(
        ["--root", str(root), "--score-report", str(tampered), "--out-dir", str(out)]
    )
    assert code == 1 and not out.exists()


def test_the_command_writes_counts_only(revealed, capsys):  # noqa: F811
    root, report = revealed
    out = root / "out"
    code = shadow_volume_split.main(
        ["--root", str(root), "--score-report", str(report), "--out-dir", str(out)]
    )
    assert code == 0
    (written,) = out.iterdir()
    data = json.loads(written.read_text(encoding="utf-8"))
    assert data["median"] == shadow_volume_split.REGISTERED_MEDIAN == 19
    assert "4821" not in written.read_text(encoding="utf-8")
    assert "counts match" in capsys.readouterr().out
