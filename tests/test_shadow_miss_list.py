"""The post-reveal miss list: same join as `shadow score`, IDs and tiers only (synthetic only)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from afterword import service, shadow
from tests.fake_models import FakeOllama, answer
from tests.test_shadow import AFTER_CAP, WEEK_LATER, make_test_label, seal, write_test_labels

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import shadow_miss_list  # noqa: E402

EXPLANATION = "Synthetic explanation that must never reach the worksheet"


@pytest.fixture
def revealed(tmp_path, fake_dev, no_live_api):
    from tests.test_preregistration import write_record
    from tests.test_store import Runs

    Runs(tmp_path, fake_dev).ingest()
    write_record(tmp_path)
    FakeOllama(
        no_live_api,
        reply=lambda body: answer(primary="LIGHTWEIGHT_ACKNOWLEDGMENT", explanation=EXPLANATION),
    )
    seal(tmp_path)
    write_test_labels(tmp_path, [make_test_label("4821", 2, WEEK_LATER)])
    service.shadow_reveal(tmp_path, now=lambda: AFTER_CAP)
    recorded = service.shadow_score(tmp_path)
    report = service.write_shadow_score(tmp_path, recorded)
    return tmp_path, report


def test_rows_match_the_recorded_score_and_list_every_collapse(revealed):
    root, report = revealed
    recorded = json.loads(report.read_text(encoding="utf-8"))
    result = shadow_miss_list.build(root, recorded)
    assert [r["comment_id"] for r in result.rows] == ["4821"]
    row = result.rows[0]
    assert row["label_class"] == "TECHNICAL_QUESTION" and row["grade"] == 2
    for condition in ("b1", "b2"):
        missed = recorded["conditions"][condition]["scores"]["all"]["consequential_missed"]
        assert (row[condition]["tier"] == "COLLAPSED") == (missed == 1)
        assert result.missed[condition] == (["4821"] if missed else [])
    assert row["b2"]["class"] == "LIGHTWEIGHT_ACKNOWLEDGMENT"
    assert result.missed["oracle"] == []  # TECHNICAL_QUESTION defaults to SURFACE


def test_paired_counts_each_way(revealed):
    root, report = revealed
    result = shadow_miss_list.build(root, json.loads(report.read_text(encoding="utf-8")))
    b1_missed = bool(result.missed["b1"])
    b2_missed = bool(result.missed["b2"])
    assert result.paired["b1_surfaced_b2_collapsed"] == int(b2_missed and not b1_missed)
    assert result.paired["b2_surfaced_b1_collapsed"] == int(b1_missed and not b2_missed)
    assert result.paired["consequential"] == 1


def test_a_count_mismatch_refuses_and_writes_nothing(revealed):
    root, report = revealed
    recorded = json.loads(report.read_text(encoding="utf-8"))
    recorded["conditions"]["b2"]["scores"]["all"]["review_reduction"]["count"] += 1
    tampered = root / "tampered.json"
    tampered.write_text(json.dumps(recorded), encoding="utf-8")
    out = root / "out"
    code = shadow_miss_list.main(
        ["--root", str(root), "--score-report", str(tampered), "--out-dir", str(out)]
    )
    assert code == 1 and not out.exists()


def test_the_command_writes_ids_and_tiers_never_text(revealed, capsys):
    root, report = revealed
    out = root / "out"
    code = shadow_miss_list.main(
        ["--root", str(root), "--score-report", str(report), "--out-dir", str(out)]
    )
    assert code == 0
    files = sorted(p.name for p in out.iterdir())
    assert "consequential-miss-review.md" in files
    for path in out.iterdir():
        assert EXPLANATION not in path.read_text(encoding="utf-8")
    assert EXPLANATION not in capsys.readouterr().out


def test_refuses_before_the_reveal(tmp_path, fake_dev, no_live_api):
    from tests.test_preregistration import write_record
    from tests.test_store import Runs

    Runs(tmp_path, fake_dev).ingest()
    write_record(tmp_path)
    FakeOllama(no_live_api, reply=lambda body: answer())
    seal(tmp_path)
    assert shadow.read_reveal(tmp_path) is None
    with pytest.raises(service.ServiceError, match="not revealed"):
        shadow_miss_list.build(tmp_path, {})
