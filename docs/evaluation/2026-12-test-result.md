# The sealed test: result

**Version:** 2 (2026-12-22, session 19)

v2 records the author's consequential-miss review (section 5) and adds the C-012 volume split, computed after the reveal (section 3). v1 (session 18) was the score.

The registered evaluation of B1 and B2 on the prospective test set, scored once after the reveal (`EVALUATION.md` v22; `PREREGISTRATION.md`, Phase 3). Counts come from `afterword shadow score` (report `reports/eval/shadow-score-20261222T171128Z.json`, git-ignored, SHA-256 `aa6598ff6194b115c908367177554dda55f2e2a760edbc1ca1caed5ff485af6b`) and from the test labels through `afterword.label_records`, counts only. No comment text was read for this report.

## 1. What was registered

Registered at **2026-11-02T17:38:08Z** by the preregistration commit `2684a79`, tagged **`prereg-v1`**. The rules below are the registered text (`EVALUATION.md` v22, "Registered thresholds" and "Frozen versions", unchanged since the tag). Nothing in `docs/` or `src/` changed between the tag and the reveal.

**Conditions** (`registry/preregistration.json`): B1 heuristic `hb-v0.2`; B2 Ollama `llama3.1:8b-instruct-q4_K_M`, digest `46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e`, prompt `pr-v0.2`, `num_ctx=4096;num_predict=200;seed=20261003;temperature=0`; policy `pp-v0.2`. Frozen with them: `tax-v0.2`, `lg-v0.7`, `norm-v0.1`, `pc-v0.1`, strict duplicate flags, application `0.2.0`. The Ollama server was not pinned.

**Definitions.** Consequential means prospective grade 2 or 3. A comment is collapsed when the policy gives it `COLLAPSED`; it is surfaced when it gets `SURFACE` or `QUEUE`. Under `pp-v0.2` the tier comes from the class default (`SURFACE` for `CORRECTION`, `CHALLENGE_OR_COUNTEREXAMPLE`, `TECHNICAL_QUESTION`, `OPPORTUNITY`, `UNCERTAIN`; `QUEUE` for `DIRECT_QUESTION`, `TECHNICAL_EXTENSION`, `CONVERSATIONAL`; `COLLAPSED` for `LIGHTWEIGHT_ACKNOWLEDGMENT`, `LIKELY_SPAM_OR_NOISE`), raised by structural flags and the pre-check, and to `SURFACE` for a failed or malformed output. Model-set `NEEDS_THREAD_CONTEXT` and `REFERENCES_SPECIFIC_CLAIM` are informational and raise nothing.

**Reference.** Every threshold is relative to the **oracle on the test set**: `pp-v0.2` applied to the test labels' own class and flags (code and link flags deterministic), computed at scoring time from the same labels.

**The five thresholds,** as registered:

| Measure | Threshold |
| --- | --- |
| Consequential recall | Consequential comments collapsed at most the larger of 1 and the number of consequential test comments divided by 20, rounded down |
| Review reduction | Comments collapsed at least 0.50 times the oracle's collapsed count |
| SURFACE size | At most 2.0 times the oracle's `SURFACE` size, **and** at most half of all test comments |
| SURFACE precision | At least 0.50 times the oracle's SURFACE precision, **and** at least 1.25 times the test set's consequential share (lift) |
| SURFACE capture | At least 1.0 times the oracle's SURFACE capture |

**The registered result (C-002):** B2 meets it when it meets all five. B1 is reported against the same thresholds. A measure resting on fewer than 20 consequential or 100 test comments is indicative.

**B2 meaningfully beats B1 (C-008)** if either (a) B2 collapses at least 3 fewer consequential comments than B1, and B2's collapsed count is no more than 5% of test comments below B1's; or (b) B2 collapses more comments than B1 by at least 5% of test comments, and B2 collapses no more consequential comments than B1. Otherwise the two are reported as not meaningfully different on the claim's terms. **No other route was registered:** the SURFACE comparison (the proposal's option (c)) and the paired counts are registered as descriptive only.

## 2. The test set

- **110 test comments, 60 graded 2 or 3, 7.13 weeks** (registered 2026-11-02T17:38:08Z, revealed 2026-12-22T15:47:24Z, `registry/reveal.json`). Stopping rule met on both targets (`targets_met`), inside the 16-week cap.
- **Sealed 110, labeled 110,** sealed without a label 0, labeled without a sealed output 0, labels made after the reveal 0. All 110 labels are initial-pass researcher labels under `lg-v0.7` and `tax-v0.2`, made 2026-11-04 to 2026-12-21.
- **Posts:** 11 published after `registered_at`. 9 are test posts, holding all 110 comments from others; 2 are excluded as posts about Afterword (`4878242`, Part 1, recorded 2026-11-10, 0 comments from others; `5153602`, recorded 2026-12-02, 6 comments from others). Both exclusions were recorded before any of their comments was labeled (neither carries the late-exclusion mark), and no sealed comment left the test set (`sealed_no_longer_in_test_set` 0).

| Test post | Published | Comments from others |
| --- | --- | --- |
| `4897934` | 2026-11-03 | 5 |
| `4982721` | 2026-11-05 | 12 |
| `5018892` | 2026-11-17 | 11 |
| `5059381` | 2026-11-24 | 9 |
| `5168456` | 2026-12-03 | 14 |
| `5185287` | 2026-12-08 | 16 |
| `5224493` | 2026-12-10 | 2 |
| `5208115` | 2026-12-15 | 6 |
| `5242894` | 2026-12-17 | 35 |

**Weekly accrual** (the shadow ledger; weeks Monday to Sunday, UTC): 12, 6, 8, 10, 12, 18, 44 comments sealed. The test set crossed 100 inside the last weekly batch; every one of the 110 was sealed before the reveal and all 110 are scored, as the stopping rule ("at least 100") allows.

**How the test set differs from `dev`.** The test set is labeled under `lg-v0.7` alone, at first read (`replied_before_labeling` 6 of 110). The `dev` columns are the registered expectation basis (494 labels, `EVALUATION.md` v21; three guide versions, mostly labeled with hindsight).

| | Test (110) | `dev` (494) |
| --- | --- | --- |
| Graded 2 or 3 | 60 (54.5%; Wilson 45.2% to 63.5%) | 158 (32.0%; 28.0% to 36.2%) |
| Grades 0 / 1 / 2 / 3 | 9 / 41 / 40 / 20 | 145 / 191 / 106 / 52 |

| Primary class (graded 2 or 3) | Test | `dev` | Default tier |
| --- | --- | --- | --- |
| `CORRECTION` | 0 | 2 (1) | `SURFACE` |
| `CHALLENGE_OR_COUNTEREXAMPLE` | 2 (2) | 26 (24) | `SURFACE` |
| `TECHNICAL_QUESTION` | 26 (26) | 79 (62) | `SURFACE` |
| `OPPORTUNITY` | 0 | 1 (1) | `SURFACE` |
| `DIRECT_QUESTION` | 1 (0) | 2 (1) | `QUEUE` |
| `TECHNICAL_EXTENSION` | 35 (24) | 101 (59) | `QUEUE` |
| `CONVERSATIONAL` | 33 (7) | 149 (9) | `QUEUE` |
| `LIGHTWEIGHT_ACKNOWLEDGMENT` | 8 (1) | 88 (1) | `COLLAPSED` |
| `LIKELY_SPAM_OR_NOISE` | 4 (0) | 44 (0) | `COLLAPSED` |
| `UNCERTAIN` | 1 (0) | 2 (0) | `SURFACE` |

The test set has a much higher consequential share (54.5% against 32.0%, and against 41.3% for the 167 `dev` labels under `lg-v0.7`) and far fewer comments in the collapsing classes: 12 of 110 (10.9%) against 132 of 494 (26.7%). That second difference caps review reduction for every condition, the oracle included.

## 3. Results

Scored once, on all 110, under `pp-v0.2`. Every B1 and B2 output was `OK` (no failed or malformed output). Flag-caused tier raises: 0 for both.

### The five measures, counts first

| | B1 `hb-v0.2` | B2 Llama | Oracle (class and labeled flags) |
| --- | --- | --- | --- |
| Consequential recall | 58 of 60 (96.7%; 88.6% to 99.1%) | 60 of 60 (100%; 94.0% to 100%) | 59 of 60 (98.3%; 91.1% to 99.7%) |
| Consequential collapsed | 2 | 0 | 1 |
| Review reduction (collapsed) | 16 of 110 (14.5%; 9.2% to 22.3%) | 10 of 110 (9.1%; 5.0% to 15.9%) | 12 of 110 (10.9%; 6.4% to 18.1%) |
| SURFACE size | 47 of 110 (42.7%; 33.9% to 52.1%) | 43 of 110 (39.1%; 30.5% to 48.4%) | 29 of 110 (26.4%; 19.0% to 35.3%) |
| SURFACE precision | 39 of 47 (83.0%; 69.9% to 91.1%) | 30 of 43 (69.8%; 54.9% to 81.4%) | 28 of 29 (96.6%; 82.8% to 99.4%) |
| SURFACE capture | 39 of 60 (65.0%; 52.4% to 75.8%) | 30 of 60 (50.0%; 37.7% to 62.3%) | 28 of 60 (46.7%; 34.6% to 59.1%) |
| Tiers `SURFACE` / `QUEUE` / `COLLAPSED` | 47 / 47 / 16 | 43 / 57 / 10 | 29 / 69 / 12 |
| Consequential by tier | 39 / 19 / 2 | 30 / 30 / 0 | 28 / 31 / 1 |

### Against the registered thresholds

The bars, computed from the oracle on these 110 labels: at most **3** consequential collapsed (60 / 20 = 3); at least **6** collapsed (0.50 x 12); `SURFACE` at most **55** (2.0 x 29 = 58, and half of 110 = 55; the second binds); SURFACE precision at least **68.2%** (0.50 x 96.6% = 48.3%, and 1.25 x 54.5% = 68.2%; the lift binds); SURFACE capture at least **46.7%** (28 of 60).

| Measure | Bar | B1 | | B2 | |
| --- | --- | --- | --- | --- | --- |
| Consequential recall | collapsed at most 3 | 2 | **met** | 0 | **met** |
| Review reduction | collapsed at least 6 | 16 (1.33 x oracle) | **met** | 10 (0.83 x oracle) | **met** |
| SURFACE size | at most 55 | 47 (1.62 x oracle; 42.7%) | **met** | 43 (1.48 x oracle; 39.1%) | **met** |
| SURFACE precision | at least 68.2% | 83.0% (0.86 x oracle; lift 1.52) | **met** | 69.8% (0.72 x oracle; lift 1.28) | **met** |
| SURFACE capture | at least 46.7% | 65.0% (1.39 x oracle) | **met** | 50.0% (1.07 x oracle) | **met** |
| **All five** | | | **met** | | **met** |

**The registered result: B2 meets all five (C-002). B1 also meets all five.** None of the measures is indicative: each rests on 60 consequential and 110 test comments.

**Margins.** B2's SURFACE precision clears the lift bar by one comment: 29 of 43 (67.4%) would not have met it. B2's capture clears its bar by two comments (28 of 60 would still meet it; 27 would not). B1's narrowest margin is recall (2 collapsed against a bar of 3).

### C-008: does B2 meaningfully beat B1?

| Rule | Counts | Holds? |
| --- | --- | --- |
| (a) Recall: B2 collapses at least 3 fewer consequential comments than B1, with a collapsed count no more than 5% of test comments (5.5) below B1's | B1 2, B2 0: a difference of 2. (B2's collapsed count, 10, is 6 below B1's 16, also outside the 5.5 allowance.) | **No** |
| (b) Reduction: B2 collapses more comments than B1 by at least 5% of test comments (5.5), with no more consequential collapsed | B2 collapses 10, B1 16: fewer, not more | **No** |

**B1 and B2 are not meaningfully different on the claim's terms.** B2 surfaces the 2 consequential comments B1 collapses, and collapses 6 fewer comments in all. The difference of 2 is inside the claim's falsifier ("within one or two consequential comments").

### Paired counts (reported, not tested)

Of the 60 consequential comments:

| | Count |
| --- | --- |
| Surfaced by B2, collapsed by B1 | 2 |
| Surfaced by B1, collapsed by B2 | 0 |
| Collapsed by both | 0 |
| At `SURFACE` under both | 23 |
| At `SURFACE` under B1 only | 16 |
| At `SURFACE` under B2 only | 7 |

The SURFACE comparison (option (c), descriptive): B1 places 9 more consequential comments at `SURFACE` than B2 (39 against 30) with a `SURFACE` 4 comments larger (47 against 43).

### Secondary measures (counts)

- **Class agreement with the labels:** B1 33 of 110, B2 43 of 110. B1 called 23 comments `CORRECTION` (none labeled so) and 24 `LIGHTWEIGHT_ACKNOWLEDGMENT` (5 agree). B2 called 29 `CHALLENGE_OR_COUNTEREXAMPLE` (2 agree) and 51 `TECHNICAL_EXTENSION` (24 agree).
- **Model-set flags (B2):** `REFERENCES_SPECIFIC_CLAIM` set on 58, agreeing with the labels on 0 (2 labeled); `NEEDS_THREAD_CONTEXT` set on 38, agreeing on 18 (24 labeled); `HOSTILE_TONE` 1, agreeing 0. Under `pp-v0.2` none of them raised a tier. B1 sets no judgment flags.
- **Prospective against retrospective (C-010), test labels:** both grades present on 106; same grade 78; same consequential split 96 (90.6%); consequential only in hindsight 0; consequential only prospectively 10.
- **Volume split (C-012):** see below.

### Volume split (C-012), computed after the reveal

A registered secondary analysis (`EVALUATION.md`, "Secondary measures"): review reduction and consequential recall for test-period weeks above the registered median of **19** comments from others per week (run `20261026T181641Z`), and for weeks at or below it. Weeks run Monday to Sunday, UTC. A week's volume is every live comment from others created in it, whatever its set (the C-009 definition behind the median). Each scored test comment is placed in the week it was created. Computed by `scripts/shadow_volume_split.py` (session 19), which refuses unless the registered score's counts are reproduced exactly; they were. No test-period week was timed, so review time per week is not reported.

| Week of | Comments from others | Test comments scored | Group |
| --- | --- | --- | --- |
| 2026-11-02 | 16 | 10 | at or below |
| 2026-11-09 | 7 | 7 | at or below |
| 2026-11-16 | 10 | 9 | at or below |
| 2026-11-23 | 10 | 10 | at or below |
| 2026-11-30 | 17 | 11 | at or below |
| 2026-12-07 | 20 | 18 | above |
| 2026-12-14 | 43 | 41 | above |
| 2026-12-21 | 4 | 4 | at or below |

The first and last weeks are partial: accrual began 2026-11-02 17:38 UTC, and the last week holds only the comments in the store by the last shadow run (2026-12-21). Weeks are grouped by arrival, not by the week a comment was sealed, so these counts differ from the ledger's.

| | Above the median | At or below |
| --- | --- | --- |
| Weeks | 2 | 6 |
| Test comments (graded 2 or 3) | 59 (28) | 51 (32) |
| B1 collapsed | 12 of 59 (20.3%; 12.0% to 32.3%) | 4 of 51 (7.8%; 3.1% to 18.5%) |
| B2 collapsed | 9 of 59 (15.3%; 8.2% to 26.5%) | 1 of 51 (2.0%; 0.3% to 10.3%) |
| Oracle collapsed | 7 of 59 (11.9%; 5.9% to 22.5%) | 5 of 51 (9.8%; 4.3% to 21.0%) |
| B1 consequential surfaced | 27 of 28 | 31 of 32 |
| B2 consequential surfaced | 28 of 28 | 32 of 32 |
| Oracle consequential surfaced | 28 of 28 | 31 of 32 |

**How to read it.** Both conditions collapse a larger share in the two busy weeks than in the six others, and recall is the same in both groups. But the split is indicative at most:

- The "above" group is **2 weeks**, and one of them (20) is a single comment over the median. If that week had one comment fewer, the busy group would be one week.
- The test period is 7 weeks (8 calendar weeks touched, two of them partial), so this is a comparison of a couple of weeks against a handful, not of volume levels in general. Weekly composition (which posts were new, and what kind of comments they drew) is mixed in with volume.
- The intervals overlap for every condition.
- Review time was not measured, so the claim's "value" is seen only through reduction and recall.

## 4. Deviations and caveats

From the repository's records (git history, the ledger, the preregistration and reveal records, the session notes):

1. **The Ollama server changed during the test period.** It was not pinned (frozen table). Version at the seal, from the seal commit message: 0.40.13. By weekly shadow commit: 0.40.14, 0.40.16, 0.40.16, 0.40.18, 0.40.18, 0.40.22, 0.40.24 (section 7). The model digest was pinned and checked by every `shadow run`, so the weights are the registered ones; whether a server version changed any output is not measured.
2. **110, not 100.** The test set crossed 100 inside the last weekly batch (44 comments, week of 2026-12-21). All 110 were sealed before the reveal; none is trimmed.
3. **Two posts excluded by amendment** (section 2), both before any of their comments was labeled.
4. **No shadow run in the week of the seal** (2026-11-02 to 2026-11-08). The first run, 2026-11-10, sealed the comments from that week. Labeling began 2026-11-04, so some comments were labeled before their outputs were sealed. Outputs were never shown before the reveal, so this does not affect blinding; it is recorded for completeness.
5. **Misnumbered shadow commits,** and one ledger entry committed twice on parallel branches then merged (section 7). The ledger holds exactly one entry per week; the messages are not the record.
6. **Post-reveal code.** `afterword shadow score` computes the IDs of collapsed consequential comments but writes counts only, and nothing computes the paired counts. After the registered score was run and recorded, a script written after the reveal (`scripts/shadow_miss_list.py`, session 18) produced the per-comment listing. It runs the same registered code (`service.shadow_score`) and captures the per-comment records that code builds, over the same sealed tiers and blind labels. It refuses to write anything unless every count equals the recorded report. On the test set every count matched. It is tested on synthetic shadow fixtures, and it changes nothing in the application. Its outputs are the miss list and the paired counts above; it changes no score. In session 19 the same pattern gave the C-012 volume split: `scripts/shadow_volume_split.py` uses that listing, joins each scored comment's creation week from the store, and refuses unless the counts match. It is also tested on synthetic data, and it changes no score either.
7. **The scoring command was checked on `dev` first.** On the 494 labels of the 2026-10-26 evaluation (rebuilt by label time; one comment since purged), `afterword evaluate` reproduced every recorded value for B1, B2 and the oracle under `pp-v0.2` (all five measures, and both post-order splits). `shadow score` uses the same `scoring.score` and `oracle_ceiling` functions. The `dev` set had grown to 544 labels by the seal; those 50 later labels were not part of the recorded values.
8. **The test set is not like `dev`** (section 2): higher consequential share, few collapsing-class comments, one guide version, labeled at first read. The `dev` expectations in `EVALUATION.md` v22 were computed on a different mix.
9. **One labeler, one blog.** Every label is the author's.
10. **The test score was computed once.** No condition, threshold, policy or sealed output was changed, and nothing was reclassified.

## 5. The consequential-miss review

Three consequential comments were collapsed by at least one condition:

| Comment ID | Label class | Grade | B1 | B2 | Oracle |
| --- | --- | --- | --- | --- | --- |
| `3o01p` | `CONVERSATIONAL` | 2 | `LIGHTWEIGHT_ACKNOWLEDGMENT`, `COLLAPSED` | `TECHNICAL_EXTENSION`, `QUEUE` | `QUEUE` |
| `3olde` | `TECHNICAL_EXTENSION` | 3 | `LIGHTWEIGHT_ACKNOWLEDGMENT`, `COLLAPSED` | `TECHNICAL_EXTENSION`, `QUEUE` | `QUEUE` |
| `3k179` | `LIGHTWEIGHT_ACKNOWLEDGMENT` | 2 | `CONVERSATIONAL`, `QUEUE` | `TECHNICAL_EXTENSION`, `QUEUE` | `COLLAPSED` |

Reviewed 2026-12-22 by reading each comment on DEV. All three were low-stakes: none called for a reply or any action beyond what a collapsed comment would get. B1's two misses (`3o01p`, `3olde`) therefore cost nothing in this test; the oracle's miss (`3k179`) reflects a labeling tension (acknowledgment class, grade 2), not a missed issue.

## 6. What the result does and does not establish

**It establishes**, for this author's DEV comments over seven weeks, labeled by the author at first read:

- Under the registered thresholds, both B1 and B2 meet all five measures. Neither buries many consequential comments: B2 collapsed none of 60, B1 2.
- B2 does not meaningfully beat B1 by the registered rule. It surfaces 2 more consequential comments, collapses 6 fewer comments in all, and puts fewer consequential comments at `SURFACE` (30 against 39).

**It does not establish:**

- **That review effort fell by much.** Collapsing is the only reduction the policy offers. B2 collapsed 10 of 110 (9.1%) and B1 16 (14.5%). Perfect classification would have collapsed only 12, because only 12 test comments fall in the collapsing classes. The thresholds are relative to that ceiling, so "met" means near the ceiling, and the ceiling is low on this test set. Review time was not measured.
- **That the model is better than a heuristic.** On the claim's own terms the two are not meaningfully different.
- **Anything about other authors, other platforms, other models, or a longer period.** Seven weeks of one author's comments, 9 posts, 110 comments.
- **That the labels are right.** They are one labeler's at first read. The `dev` self-agreement check (2026-10-23) found low class agreement over two to three weeks, and `lg-v0.7` has no self-agreement check of its own.
- **Anything from `dev` as a test result.** The `dev` figures in this report are development evidence: the policy, heuristic threshold and B2 choice were tuned on them. From now on, any rerun, retuning or rescoring of the test set is development evidence too.

## 7. Shadow commits and the ledger

Each commit that changed `registry/shadow-ledger.jsonl`, mapped to the entry it added and the week of that entry (`week_start`, Monday UTC). Commit times are the author's local times (UTC-8).

| Commit | Date | Message says | Ledger entry | Week of | Comments | Ollama (message) |
| --- | --- | --- | --- | --- | --- | --- |
| `18dd513` | 2026-11-10 | week 1 | 1, `shadow-20261110T151817Z` | 2026-11-09 | 12 | 0.40.14 |
| `6eb17af` | 2026-11-17 | week 2 | 2, `shadow-20261117T190431Z` | 2026-11-16 | 6 | 0.40.16 |
| `657c0e7` | 2026-11-23 | week 3 | 3, `shadow-20261123T153942Z` | 2026-11-23 | 8 | 0.40.16 |
| `0f5ec32` | 2026-11-30 | week 4 | 4, `shadow-20261130T151629Z` | 2026-11-30 | 10 | 0.40.18 |
| `409353d` | 2026-12-07 | week 4 | 5, `shadow-20261207T151703Z` | 2026-12-07 | 12 | 0.40.18 |
| `80bf298` | 2026-12-07 | week 5 | 5, the same line | 2026-12-07 | 12 | 0.40.18 |
| `fec248e` | 2026-12-07 | merge | none (merges the two above; the line appears once) | | | |
| `3845d3f` | 2026-12-14 | week 6 | 6, `shadow-20261214T150937Z` | 2026-12-14 | 18 | 0.40.22 |
| `ef12eee` | 2026-12-21 | week 6 | 7, `shadow-20261221T205730Z` | 2026-12-21 | 44 | 0.40.24 |

- **Misnumbered messages:** `409353d` says week 4 and holds the week-5 entry; `ef12eee` says week 6 and holds the week-7 entry. `409353d` and `80bf298` add the identical line from the same parent and were merged by `fec248e`.
- **One shadow run per week, confirmed:** 7 ledger entries, 7 distinct `week_start` values, consecutive Mondays from 2026-11-09 to 2026-12-21, entry counts summing to 110. `shadow verify` matched all 7 files before the reveal and again inside `shadow score`. The week of the seal (2026-11-02) has no run; its comments were sealed in the first.
