"""List the consequential test comments each condition collapsed, after the reveal.

Written after the reveal (session 18, 2026-12-22), for the consequential-miss
review (``EVALUATION.md``). ``afterword shadow score`` computes the missed IDs
but keeps only counts, and nothing computes the paired counts, so this script
captures the per-comment records that ``service.shadow_score`` itself builds,
over the same sealed tiers and blind labels. It changes nothing in the
application, scores nothing new, and refuses to write anything unless every
count it sees equals the recorded score report: it is a listing of the
registered score, not a rescore.

Output, all git-ignored under ``reports/eval/``: a worksheet
(``consequential-miss-review.md``) with one row per consequential comment that
B1, B2, or the oracle collapsed, and a JSON file with the same rows and the
paired counts. Both hold comment IDs, classes, grades, and tiers only, never
comment text or explanations. The console prints counts and IDs.

Usage (the report is the one ``afterword shadow score`` wrote):
    uv run python scripts/shadow_miss_list.py --score-report <report>.json
Exit status: 0 when written, 1 when the counts differ from the report, 2 for bad usage.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from unittest import mock

from afterword import label_records, scoring, service

CONDITIONS: tuple[str, ...] = ("b1", "b2")
COLLAPSED: str = scoring.COLLAPSED
SURFACE: str = "SURFACE"
WORKSHEET: str = "consequential-miss-review.md"
NOTE_COLUMNS: tuple[str, ...] = (
    "What the comment was",
    "Why it was missed",
    "Did the miss matter",
    "Does the label look wrong",
)


class MismatchError(Exception):
    """The recomputed counts differ from the recorded score report."""


@dataclass(frozen=True)
class MissList:
    """The per-comment listing behind the recorded score. IDs, classes, and tiers only."""

    rows: list[dict[str, Any]]
    missed: dict[str, list[str]]
    paired: dict[str, int]
    # Every scored comment: its tier under B1, B2, and the oracle, and whether
    # it is consequential. For other post-reveal listings (the volume split).
    tiers: dict[str, dict[str, Any]] = field(default_factory=dict)


@contextmanager
def _capturing() -> Iterator[list[list[scoring.Scored]]]:
    """Record every item list ``scoring.score_by_post_order`` is given, in call order.

    :yields: The captured item lists, filled while the context is open.
    """
    captured: list[list[scoring.Scored]] = []
    original: Callable[[Iterable[scoring.Scored]], dict[str, scoring.Score]] = (
        scoring.score_by_post_order
    )

    def wrapper(items: Iterable[scoring.Scored]) -> dict[str, scoring.Score]:
        rows = list(items)
        captured.append(rows)
        return original(rows)

    with mock.patch.object(scoring, "score_by_post_order", wrapper):
        yield captured


def _consequential(label: dict[str, Any]) -> bool:
    grade = label.get("consequential_prospective")
    return isinstance(grade, int) and grade >= label_records.CONSEQUENTIAL_FROM


def _normalized(value: Any) -> Any:
    return json.loads(json.dumps(value))


def build(root: Path, recorded: dict[str, Any]) -> MissList:
    """Rebuild the registered score's per-comment records and check them against the report.

    :param root: Repository root.
    :param recorded: The recorded ``shadow-score-<time>.json`` report.
    :returns: The rows of consequential comments any condition collapsed, the
        missed IDs per condition and for the oracle, and the paired counts.
    :raises MismatchError: If any recomputed count differs from the report.
    """
    with _capturing() as captured:
        result = service.shadow_score(root)
    keys = ("policy_version", "revealed_at", "labels_before_reveal", "conditions", "oracle")
    for key in (*keys, "labels_after_reveal_excluded"):
        if _normalized(result.get(key)) != recorded.get(key):
            raise MismatchError(f"'{key}' differs from the recorded score report")
    by_condition = dict(zip(result["conditions"], captured, strict=True))

    items = {c: {i.comment_id: i for i in by_condition[c]} for c in CONDITIONS}
    labels = {i.comment_id: i.label for c in CONDITIONS for i in by_condition[c]}
    oracle_tier = {
        comment_id: label_records._oracle_tier(
            label,
            with_flags=True,
            rsc=label_records.RSC_KEEP,
            policy_version=str(result["policy_version"]),
        ).name
        for comment_id, label in labels.items()
    }
    oracle = recorded["oracle"]["class_and_flags"]
    tiers = Counter(oracle_tier.values())
    cons_tiers = Counter(t for i, t in oracle_tier.items() if _consequential(labels[i]))
    if {t: tiers[t] for t in oracle["by_tier"]} != oracle["by_tier"] or {
        t: cons_tiers[t] for t in oracle["consequential_by_tier"]
    } != oracle["consequential_by_tier"]:
        raise MismatchError("per-comment oracle tiers differ from the recorded oracle counts")

    consequential = sorted(i for i, label in labels.items() if _consequential(label))
    tier = {c: {i: items[c][i].tier for i in items[c]} for c in CONDITIONS}
    tier["oracle"] = oracle_tier
    missed = {c: [i for i in consequential if tier[c].get(i) == COLLAPSED] for c in tier}
    for c in CONDITIONS:
        if len(missed[c]) != recorded["conditions"][c]["scores"]["all"]["consequential_missed"]:
            raise MismatchError(f"{c}: missed count differs from the recorded score report")

    def collapsed(c: str, i: str) -> bool:
        return tier[c].get(i) == COLLAPSED

    def at_surface(c: str, i: str) -> bool:
        return tier[c].get(i) == SURFACE

    paired = {
        "consequential": len(consequential),
        "b1_surfaced_b2_collapsed": sum(
            1 for i in consequential if not collapsed("b1", i) and collapsed("b2", i)
        ),
        "b2_surfaced_b1_collapsed": sum(
            1 for i in consequential if not collapsed("b2", i) and collapsed("b1", i)
        ),
        "both_collapsed": sum(
            1 for i in consequential if collapsed("b1", i) and collapsed("b2", i)
        ),
        "surface_both": sum(
            1 for i in consequential if at_surface("b1", i) and at_surface("b2", i)
        ),
        "surface_b1_only": sum(
            1 for i in consequential if at_surface("b1", i) and not at_surface("b2", i)
        ),
        "surface_b2_only": sum(
            1 for i in consequential if at_surface("b2", i) and not at_surface("b1", i)
        ),
    }
    rows = []
    for i in consequential:
        if not any(collapsed(c, i) for c in tier):
            continue
        rows.append(
            {
                "comment_id": i,
                "label_class": labels[i].get("primary_class"),
                "grade": labels[i].get("consequential_prospective"),
                **{
                    c: {
                        "outcome": items[c][i].outcome,
                        "class": items[c][i].primary_class,
                        "tier": items[c][i].tier,
                    }
                    for c in CONDITIONS
                },
                "oracle_tier": oracle_tier[i],
            }
        )
    per_comment = {
        i: {**{c: tier[c][i] for c in tier}, "consequential": _consequential(labels[i])}
        for i in sorted(labels)
    }
    return MissList(rows=rows, missed=missed, paired=paired, tiers=per_comment)


def worksheet(result: MissList, report_name: str) -> str:
    """Render the miss-review worksheet: one row per comment ID, empty note columns.

    :param result: Output of :func:`build`.
    :param report_name: The recorded score report the rows were checked against.
    :returns: Markdown text, IDs, classes, grades, and tiers only.
    """
    head = [
        "Comment ID",
        "Label class",
        "Grade",
        "B1 class",
        "B1 tier",
        "B2 class",
        "B2 tier",
        "Oracle tier",
        *NOTE_COLUMNS,
    ]
    lines = [
        "# Consequential-miss review worksheet",
        "",
        f"Rows checked against `{report_name}`. Every consequential test comment "
        "(prospective grade 2 or 3) that B1, B2, or the oracle collapsed under the "
        "registered policy. Git-ignored: for the author's notes only.",
        "",
        "| " + " | ".join(head) + " |",
        "| " + " | ".join("---" for _ in head) + " |",
    ]
    for r in result.rows:
        cells = [
            f"`{r['comment_id']}`",
            f"`{r['label_class']}`",
            str(r["grade"]),
            f"`{r['b1']['class']}`",
            r["b1"]["tier"],
            f"`{r['b2']['class']}`" if r["b2"]["outcome"] == "OK" else r["b2"]["outcome"],
            r["b2"]["tier"],
            r["oracle_tier"],
            *("" for _ in NOTE_COLUMNS),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    """Check the listing against the recorded score, then write the worksheet and JSON.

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
    recorded = json.loads(report.read_text(encoding="utf-8"))
    try:
        result = build(root, recorded)
    except MismatchError as exc:
        print(f"refused, nothing written: {exc}")
        return 1
    out = Path(args.out_dir) if args.out_dir else root / service.EVAL_ROOT
    out.mkdir(parents=True, exist_ok=True)
    (out / WORKSHEET).write_text(worksheet(result, report.name), encoding="utf-8")
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    data = out / f"shadow-miss-list-{stamp}.json"
    payload = {"score_report": report.name, "rows": result.rows, "missed": result.missed}
    payload["paired"] = result.paired
    data.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("counts match the recorded score report")
    for name, ids in result.missed.items():
        print(f"{name}: {len(ids)} consequential collapsed: {', '.join(ids) or 'none'}")
    print("paired: " + ", ".join(f"{k} {v}" for k, v in result.paired.items()))
    print(f"worksheet: {out / WORKSHEET}")
    print(f"data: {data}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
