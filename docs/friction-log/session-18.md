# Session 18: the sealed test, scored once (2026-12-22)

Curated from the session notes. No real comment text, names, or handles. The session read IDs, labels, classes, flags, and sealed tiers only; no comment text was opened, and no data went to any external model (no audit, project policy `never`).

### 2026-12-22 16:45 - The values recorded at preregistration are on 494 labels; `dev` now has 544

**Platform:** Project

**Type:** SURPRISE

**Class:** PROJECT

**Task:** Check `afterword shadow score` before using it, by running the shared scoring code on `dev` and comparing with the values recorded at preregistration (`EVALUATION.md` v21 and v22).

**Expectation:** `afterword evaluate` on `dev` reproduces the recorded table.

**Observation:** It did not, at first: `dev` holds 544 live labels now (50 initial labels made after the 2026-10-26 evaluation, on comments that arrived before the seal), so B1 scored 182 of 185 and 85 collapsed, against the recorded 155 of 158 and 79. Rebuilding the label set as it stood at the 2026-10-26 evaluation, by label time (495 IDs, none relabeled since, one comment since purged), and passing it as `--ids` reproduced all 15 recorded values (B1, B2 and the oracle, five measures each) and both post-order splits exactly.

**Evidence:** `reports/eval/20261222T164528Z-b1-hb-v0.2-pp-v0.2.json`, `reports/eval/20261222T164529Z-b2-llama3.1_8b-instruct-q4_K_M-pp-v0.2.json` (git-ignored, counts).

**Workaround:** The time-based rebuild; the ID file stayed in the session scratchpad.

**Consequence:** The recorded `dev` expectations describe 494 labels, not the frozen `dev` corpus `v1` (544 records). The result report says so.

### 2026-12-22 17:00 - `shadow score` computes the miss IDs and throws them away

**Platform:** Project

**Type:** FRICTION

**Class:** PROJECT

**Task:** Prepare the consequential-miss review by comment ID, and the registered descriptive paired counts.

**Expectation:** The registered scoring command writes the IDs, as `evaluate --misses` does on `dev`.

**Observation:** `service.shadow_score` keeps only `Score.counts`; `scoring.score` computes `missed_ids` but they are dropped. Nothing computes the oracle's per-comment tiers or the paired counts. Changing `src/` would change the frozen application.

**Evidence:** `src/afterword/service.py` (`shadow_score`), `src/afterword/scoring.py` (`Score.missed_ids`).

**Workaround:** Decided by the author: run `shadow score` once and record it first; then a script written after the reveal, outside `src/`, captures the per-comment records the registered code builds and refuses to write anything unless every count equals the recorded report. `scripts/shadow_miss_list.py`, tested on synthetic shadow fixtures.

**Consequence:** Recorded in the result report as post-reveal code. It produced the miss list and the paired counts and changed no score.

### 2026-12-22 17:11 - The score, once

**Platform:** Project

**Type:** SURPRISE

**Class:** PROJECT

**Task:** Score B1 and B2 on the 110 sealed test comments under `pp-v0.2`.

**Observation:** Labels before the reveal 110, after 0. B1: recall 58 of 60, collapsed 16, `SURFACE` 47, precision 39 of 47, capture 39 of 60. B2: 60 of 60, 10, 43, 30 of 43, 30 of 60. Oracle: 59 of 60, 12, 29, 28 of 29, 28 of 60. Both meet all five registered thresholds; B2's precision by one comment. C-008: neither registered rule holds. Every output `OK`; no flag-caused raises.

**Evidence:** `reports/eval/shadow-score-20261222T171128Z.json`, SHA-256 `aa6598ff6194b115c908367177554dda55f2e2a760edbc1ca1caed5ff485af6b`.

**Consequence:** `docs/evaluation/2026-12-test-result.md`; C-002 held, C-008 falsified, on the registered terms.

### 2026-12-22 17:25 - The test set does not look like `dev`

**Platform:** Project

**Type:** SURPRISE

**Class:** DOMAIN

**Observation:** 60 of 110 test comments are graded 2 or 3 (54.5%), against 158 of 494 on `dev` (32.0%) and 69 of 167 `dev` labels under `lg-v0.7` (41.3%). Only 12 of 110 sit in the collapsing classes (acknowledgment and spam), against 132 of 494. All 26 test comments labeled `TECHNICAL_QUESTION` are graded 2 or 3.

**Consequence:** The oracle collapses only 12, so the reduction thresholds, relative to it, are low bars in absolute terms. The report says "met" means near a low ceiling.

### 2026-12-22 17:30 - The shadow ledger against its commit messages

**Platform:** Project

**Type:** SURPRISE

**Class:** ENVIRONMENT

**Observation:** Seven ledger entries, one per Monday-to-Sunday week from 2026-11-09 to 2026-12-21. The commit messages number them 1, 2, 3, 4, 4, 5, 6, 6. `409353d` ("week 4") and `80bf298` ("week 5") add the identical week-5 line from the same parent, merged by `fec248e`; `ef12eee` ("week 6") holds week 7. The week of the seal has no run; its comments were sealed in the first. The Ollama server moved from 0.40.13 at the seal to 0.40.24 by the last run.

**Consequence:** The mapping is in the result report, section 7. The ledger is the record.

### 2026-12-22 17:40 - Two tests fail on the calendar, not on code

**Platform:** Project

**Type:** FRICTION

**Class:** PROJECT

**Observation:** `tests/test_shadow.py::test_status_reports_targets_as_met_or_not_never_the_grade_count` and `tests/test_self_agreement.py::test_the_draw_command_writes_ids_and_a_record_and_prints_counts_only` fail on both Python 3.14 and 3.12. Their CLI paths use the real clock against synthetic fixtures: the synthetic 16-week cap passed on 2026-11-30, and a synthetic label has aged into the self-agreement pool. Unrelated to this session's change; 801 other tests pass.

**Follow-up:** For the author: pin the clock in those two tests. Not changed in this session.

## Session summary

**Goal:** Score the sealed test once, prepare the consequential-miss review, and write the evaluation report.

**Completed:** The registered rules restated from `EVALUATION.md` v22. The scoring path checked on `dev` (all recorded values reproduced on the 494 labels). `shadow score` run once and recorded. A post-reveal miss-list script, tested on synthetic data, which matched every count. The result report, `docs/evaluation/2026-12-test-result.md`. Claims entries for C-002 (held), C-008 (falsified) and C-010. The miss-review worksheet (git-ignored).

**Claims affected:** C-002, C-008, C-010.

**ADRs affected:** None.

**Scope pressure:** Changing `shadow_score` in `src/` to write the miss IDs (rejected: frozen application; a script outside `src/` instead). Computing the C-012 volume split, which needs per-comment arrival weeks joined to the sealed tiers (not done; left for the author's decision). Rescoring under `pp-v0.1` to see what B2's 58 `REFERENCES_SPECIFIC_CLAIM` flags would have cost (not done: it would be a rescore).

**Next smallest useful step:** The author's consequential-miss review of the three IDs, then section 5 of the report.
