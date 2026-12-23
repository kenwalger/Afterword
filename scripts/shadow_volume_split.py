"""Split the test result by weekly volume (C-012), after the reveal.

Written after the reveal (session 19, 2026-12-22). ``EVALUATION.md`` registers
the volume split as a secondary analysis: review reduction and consequential
recall reported separately for test-period weeks above the registered median
volume of comments from others (19 per week, run ``20261026T181641Z``) and for
weeks at or below it, weeks Monday to Sunday, UTC. No command computes it.

The per-comment tiers come from ``shadow_miss_list.build``, which captures the
records the registered ``service.shadow_score`` builds and refuses unless every
count equals the recorded score report. Each scored comment is placed in the
week of its creation time. A week's volume is every live comment from others
created in it, from the local store, whatever its set: the C-009 definition
behind the median. The test comments alone are counted beside it. Nothing is
rescored, and the application is unchanged.

Output: one JSON file under ``reports/eval/`` (git-ignored), counts only, no
comment IDs. The console prints counts.

Usage (the report is the one ``afterword shadow score`` wrote):
    uv run python scripts/shadow_volume_split.py --score-report <report>.json
Exit status: 0 when written, 1 when the counts differ from the report, 2 for bad usage.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

import shadow_miss_list

from afterword import baseline, label_records, preregistration, service

REGISTERED_MEDIAN: int = 19
GROUPS: tuple[str, ...] = ("above", "at_or_below")
CONDITIONS: tuple[str, ...] = ("b1", "b2", "oracle")
COLLAPSED: str = shadow_miss_list.COLLAPSED


def _share(k: int, n: int) -> dict[str, Any]:
    low, high = label_records.wilson(k, n)
    return {"count": k, "of": n, "wilson95": [round(low, 4), round(high, 4)]}


def _store_weeks(
    root: Path, record: preregistration.Preregistration
) -> tuple[Counter[date], Counter[date], dict[str, date]]:
    """Count live comments from others by creation week, all sets and test only.

    :param root: Repository root.
    :param record: The preregistration record, for set membership.
    :returns: Weekly counts of all comments from others, of test comments, and
        each test comment's week.
    """
    repo = service.open_store(root)
    try:
        cid = service._pick_connection(repo, None)
        subjects = service._subjects(repo, cid)
        sets = service._store_sets(repo, cid, subjects, record)
    finally:
        repo.close()
    every: Counter[date] = Counter()
    test: Counter[date] = Counter()
    week_of: dict[str, date] = {}
    for s in subjects:
        created = s.comment.created_at
        if created is None:
            continue
        week = baseline.week_start(created)
        every[week] += 1
        if sets.get(s.comment.comment_id) == preregistration.TEST:
            test[week] += 1
            week_of[s.comment.comment_id] = week
    return every, test, week_of


def split(
    root: Path, recorded: dict[str, Any], *, median: int = REGISTERED_MEDIAN
) -> dict[str, Any]:
    """Join the registered score's per-comment tiers to weekly volume, and split the weeks.

    :param root: Repository root.
    :param recorded: The recorded ``shadow-score-<time>.json`` report.
    :param median: Weeks with more comments from others than this are ``above``.
    :returns: Per week, its volume and test comments; per group, its weeks,
        comments, and each condition's collapsed and consequential-surfaced counts.
    :raises shadow_miss_list.MismatchError: If any count differs from the recorded
        report, or a scored comment has no test-period week.
    """
    listing = shadow_miss_list.build(root, recorded)
    record = preregistration.load(root)
    if record is None:  # build raised already; kept for the type checker
        raise shadow_miss_list.MismatchError("no preregistration record")
    every, test, week_of = _store_weeks(root, record)
    first = baseline.week_start(record.registered_at)
    last = baseline.week_start(datetime.fromisoformat(str(recorded["revealed_at"])))
    weeks: list[date] = []
    current = first
    while current <= last:
        weeks.append(current)
        current += timedelta(days=7)
    scored_week = {i: week_of.get(i) for i in listing.tiers}
    if any(w is None or w not in weeks for w in scored_week.values()):
        raise shadow_miss_list.MismatchError("a scored comment has no test-period week")
    rows = []
    for week in weeks:
        rows.append(
            {
                "week_start": week.isoformat(),
                "comments_from_others": every[week],
                "test_comments_in_store": test[week],
                "test_comments": sum(1 for w in scored_week.values() if w == week),
                "group": "above" if every[week] > median else "at_or_below",
            }
        )
    groups: dict[str, Any] = {}
    for group in GROUPS:
        in_group = {r["week_start"] for r in rows if r["group"] == group}
        ids = [i for i, w in scored_week.items() if w is not None and w.isoformat() in in_group]
        consequential = [i for i in ids if listing.tiers[i]["consequential"]]
        groups[group] = {
            "weeks": len(in_group),
            "comments_from_others": sum(
                r["comments_from_others"] for r in rows if r["group"] == group
            ),
            "test_comments": len(ids),
            "consequential": len(consequential),
            **{
                c: {
                    "collapsed": _share(
                        sum(1 for i in ids if listing.tiers[i][c] == COLLAPSED), len(ids)
                    ),
                    "consequential_surfaced": _share(
                        sum(1 for i in consequential if listing.tiers[i][c] != COLLAPSED),
                        len(consequential),
                    ),
                }
                for c in CONDITIONS
            },
        }
    if sum(g["test_comments"] for g in groups.values()) != len(listing.tiers):
        raise shadow_miss_list.MismatchError("week groups do not hold every scored comment")
    return {
        "score_report_revealed_at": recorded["revealed_at"],
        "median": median,
        "weeks": rows,
        "groups": groups,
    }


def main(argv: list[str] | None = None) -> int:
    """Check the counts against the recorded score, then write the split.

    :param argv: Command-line arguments, without the program name.
    :returns: Process exit status.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".")
    parser.add_argument("--score-report", required=True, help="the recorded shadow score JSON")
    parser.add_argument("--out-dir", help="default: reports/eval under --root")
    args = parser.parse_args(argv)
    root = Path(args.root)
    report = Path(args.score_report)
    try:
        result = split(root, json.loads(report.read_text(encoding="utf-8")))
    except shadow_miss_list.MismatchError as exc:
        print(f"refused, nothing written: {exc}")
        return 1
    out = Path(args.out_dir) if args.out_dir else root / service.EVAL_ROOT
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    path = out / f"shadow-volume-split-{stamp}.json"
    path.write_text(
        json.dumps({"score_report": report.name, **result}, indent=2) + "\n", encoding="utf-8"
    )
    print(f"counts match the recorded score report; median {result['median']}")
    for r in result["weeks"]:
        print(
            f"week {r['week_start']}: comments from others {r['comments_from_others']}, "
            f"test scored {r['test_comments']} ({r['group']})"
        )
    for name, g in result["groups"].items():
        parts = [
            f"{name}: {g['weeks']} weeks, {g['test_comments']} test, "
            f"{g['consequential']} consequential"
        ]
        for c in CONDITIONS:
            col, sur = g[c]["collapsed"], g[c]["consequential_surfaced"]
            parts.append(
                f"{c} collapsed {col['count']} of {col['of']}, "
                f"surfaced {sur['count']} of {sur['of']}"
            )
        print("; ".join(parts))
    print(f"data: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
