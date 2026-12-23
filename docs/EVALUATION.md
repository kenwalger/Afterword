# Evaluation Plan

**Version:** 23 (2026-12-22)

v23 (2026-12-22, sessions 18 and 19) points to the registered result, scored once after the reveal: `docs/evaluation/2026-12-test-result.md` (110 test comments, 60 graded 2 or 3, 7.13 weeks). **C-002 held:** B2 meets all five registered thresholds (B1 does too). **C-008 falsified:** B2 does not meaningfully beat B1 by the registered rule. Nothing registered in this document changes.

v22 (2026-10-26, later in session 15) records the author's decisions on the registered thresholds (`docs/proposals/accepted/2026-10-26-registered-thresholds.md`): thresholds are relative to the oracle computed on the test set, the five thresholds and the rule for B2 meaningfully beating B1 are written under "Registered thresholds", and the frozen versions under "Frozen versions", with the application at `0.2.0`. Part 1 is published after the seal and excluded by amendment. They are registered when the preregistration commit seals them. Decided 2026-10-27 (the author): the accrual estimate and the volume-split median (19) from run `20261026T181641Z` are the registered values; the seal-day probe does not replace them.

v21 (2026-10-26, session 15) records the calibration pass on the 150 publication-order labels under `lg-v0.7` (complete) and every `dev` result recomputed on all 494 labels of run `20261026T181641Z`: the label summary, the oracle ceiling, B1 and Llama under `pp-v0.2`, and the accrual estimate and volume-split median. Draft thresholds are in `docs/proposals/accepted/2026-10-26-registered-thresholds.md`, for the author's decision. Nothing is registered yet.

v20 (2026-10-23, session 13) records the `dev` self-agreement check (all 112 drawn; consequential agreement 80 of 112, class kappa 0.358) with its pace evidence, and the author's decisions: the guide is revised to `lg-v0.7`, the 150 publication-order labels are relabeled under it with the calibration pass, and no second self-agreement cycle runs before preregistration. Nothing is registered yet.

v19 (2026-10-18, later in session 12) follows ADR-010's amendment: the test set is defined by the recorded `registered_at`, and posts about Afterword itself are excluded from it (`excluded_posts` in the preregistration record). Nothing is registered yet.

v18 (2026-10-18, session 12) records three preregistration decisions by the author: the pre-check's two known gaps (adv-109, adv-110) are registered as known limitations of `pc-v0.1`, with a multilingual pre-check carried to V2; duplicate flags stay strict; no secondary comparisons in V1. It also names the commands that carry out the accrual procedure, built in session 12. Nothing is registered yet.

v17 (2026-10-18, later the same day) records the author's decisions: B2 is Llama, with B1 as the baseline; `pp-v0.2` is the applied policy; the class-based ceiling is accepted for V1, with thresholds to be set against the oracle under `pp-v0.2`; the self-agreement check runs on or after 2026-10-22; the calibration pass is dropped unless that check shows a problem. Nothing is registered yet.

v16 (2026-10-18, `dev` labeling complete on run `20261018T173927Z`) records the label summary of all 478 `dev` labels, the recomputed accrual estimate, and the oracle ceilings of `pp-v0.1` and `pp-v0.2` with SURFACE measures. Nothing registered changes; nothing is chosen.

v15 (2026-10-08, later the same day) records that the author's pre-check hypothesis was refuted, and adds an observation for the session 9 design question: Llama's mistaken challenge calls on technical extensions concentrate consequential comments. Nothing registered changes; nothing is chosen.

v14 (2026-10-08, later the same day, after the first full model pass on `dev`) records the dev-set evaluation of B1 and the Llama candidate under `pp-v0.1` and `pp-v0.2` (`docs/benchmarks/2026-10-08-dev-set-evaluation.md`), that `pc-v0.1` is English-only, and a counts-only language measurement. Nothing registered changes; nothing is chosen.

v13 (2026-10-08, before preregistration, after the first model runs on a 50-comment `dev` subset) makes SURFACE size, SURFACE precision, and SURFACE capture co-primary measures (`docs/proposals/accepted/2026-10-08-surface-co-primary.md`), records that class is a weak proxy for consequence under `pp-v0.1` as the open design question for session 9, and adds the model options (context size) to what every result records. Nothing else registered changes; nothing is registered yet.

v12 (2026-10-07, later the same day, after the first ingest of real data and before any model classified a real comment) records B1 on `dev` (`hb-v0.1`, and `hb-v0.2` with its length threshold tuned on `dev`), the candidate policy `pp-v0.2`, and how both are scored offline. Nothing registered changes.

v11 (2026-10-07, with 302 `dev` labels and before any classification of a real comment) records a second provisional accrual estimate and oracle ceiling, reported for all 302 labels and separately for the 150 in publication order and the 152 in shuffled order, with a ceiling without any `REFERENCES_SPECIFIC_CLAIM` raises. Nothing registered changes.

v10 (2026-10-04, after the `pr-v0.2` synthetic benchmark, before any classification of a real comment) records that model-set flags which can only raise tiers each erode review reduction, two candidate designs to evaluate on `dev`, and the duplicate-flag decision left for preregistration. No policy or prompt changes.

v9 (2026-10-04, `tax-v0.2` and `pr-v0.2`, before any classification of a real comment) makes `CONTAINS_CODE` and `CONTAINS_LINK` structural for B1 and B2 and drops them from model flag precision, and adds a third oracle ceiling without `tax-v0.1` `REFERENCES_SPECIFIC_CLAIM` raises.

v8 (2026-10-04, later the same day, still before any classification of a real comment) adds the volume split as a secondary analysis (C-012) and records a provisional oracle ceiling for `pp-v0.1` on the 150 `dev` labels.

v7 (2026-10-04, with 150 of the `dev` comments labeled and before any classification of a real comment) records a provisional accrual estimate from the partial consequential share. Nothing registered exists yet, so nothing registered changes.

v6 (2026-10-03, after a benchmark on synthetic data only, before any classification of a real comment) adds flag precision and flag-caused tier raises as secondary measures. The synthetic benchmark showed one candidate model setting tier-raising flags on most cases (`docs/benchmarks/2026-10-03-synthetic-local-models.md`).

v5 (2026-10-03, before any label or classification existed) states that V1 measurement uses researcher labels only, and that random and targeted samples are never mixed (`LABELING-AT-SCALE.md`).

v4 (2026-10-03, before any classifier ran) fixes exactly one model as B2 at preregistration, with every other model a secondary comparison; states that B1 and B2 share the same pre-check and structural flags; and adds the normalization version, pre-check version, and model digest to what every result records.

v3 replaces the historical post-level split (`test-natural`, `test-enriched`) with a prospective test set (ADR-010, amended 2026-10-02; `docs/proposals/accepted/2026-10-02-corpus-targets.md`).

## Evaluation question

Can assisted triage reduce immediate review effort without materially increasing the chance that a consequential comment is missed, and does the model add value beyond simple heuristics?

## Why ordinary accuracy is insufficient

Comment classes are imbalanced and error costs are asymmetric. Correctly labeling hundreds of acknowledgments can produce excellent aggregate accuracy while one consequential counterexample is buried. Overall classification accuracy is never the primary success metric.

## Corpus

All corpus material is versioned (`corpus-vN`) and described in a manifest with content hashes. Selection method is documented for every set.

| Set | Purpose | Selection | Sealed? |
| --- | --- | --- | --- |
| `dev` | Prompt, policy, and heuristic iteration | Every historical comment from others, frozen at preregistration | No |
| `test` | Review reduction, consequential recall, and miss analysis | Every comment from others on posts published after the preregistration time (`registered_at`, sealed by the preregistration commit), except posts about Afterword itself, accrued until the stopping rule | Yes: labeled blind, classifier outputs hashed and hidden until accrual stops |
| `adversarial` | Robustness, including prompt injection | Synthetic and hand-picked hard cases | No, reported separately |

The test set is disjoint from `dev` by post and by time. Comments that arrive after preregistration on posts published before it belong to neither set; their count is reported. So do comments on posts about Afterword itself, listed in the preregistration record's `excluded_posts` (ADR-010, amended 2026-10-18): a post published after preregistration is added there by a recorded amendment before any of its comments is labeled, and it counts toward neither target.

The test set is at natural base rates by construction, so review reduction and recall are measured on the same set. No enriched sample is drawn: recall uses every consequential comment the test set accrues.

### Label sources

V1 measurement uses researcher labels only: the author's own labels of `dev` and `test`, made per `LABELING-GUIDE.md` and recorded with `sample_kind: researcher`. Other label sources described in `LABELING-AT-SCALE.md` (random collapsed-tier audits, targeted or in-app exercises) are future work and play no part in any V1 result.

Random and targeted samples must never be mixed in one measure. A random sample estimates a rate; a targeted sample is chosen for what it is likely to contain, so pooling it with a random one biases every rate computed from the pool. Each label's `sample_kind` keeps them apart.

### Accrual procedure

1. Preregistration (below) is committed. The recorded `registered_at` it seals is the start of accrual; posts published after it are test posts, unless excluded.
2. Each week: sync; run B1 and B2 in shadow mode on new test comments; write their outputs to a git-ignored file and commit its SHA-256. Nothing is shown. (`afterword shadow run`; the hash goes to `registry/shadow-ledger.jsonl`, committed that week.)
3. Each week: the author labels the new test comments per `LABELING-GUIDE.md`, at first read where possible and before replying where possible. The label records `replied_before_labeling`.
4. Accrual continues until the stopping rule is met (`afterword shadow status` says whether each target is met, without outputs or grade counts).

The tools take the start of accrual from `registry/preregistration.json` (`registered_at`), which is committed in the preregistration commit and therefore written a few minutes before it. No post is published between the two (`PREREGISTRATION.md`), so the recorded time and the commit give the same test set. After the stopping rule: `afterword shadow verify`, then `afterword shadow reveal` (refused unless the hashes match and the rule is met), then `afterword shadow score`, once.

### Stopping rule

Stop accrual when **both** targets are reached:

- at least **20 test comments graded consequential** (prospective grade 2 or 3), and
- at least **100 test comments** in total.

Stop at **16 weeks after the preregistration time** (`registered_at`, sealed by the preregistration commit) if that comes first.

If the 16-week cap ends accrual, report which targets were met, with counts. Recall resting on fewer than 20 consequential comments is indicative; review reduction resting on fewer than 100 comments is indicative. Report the total number of test comments and the number graded consequential in every case.

### Accrual estimate (recompute before preregistration)

The proposal estimated accrual time from the trailing 13 weeks of volume (mean 17 comments from others per week) and an **assumed** consequential share of 15% (plausible range 10% to 20%). For both targets together: about 6 to 7 weeks when the share is 20% or more (the 100-comment target binds), about 8 to 10 weeks at 15%, about 12 at 10%, and beyond the 16-week cap below about 8%.

Once `dev` labeling is complete, recompute this estimate with the observed consequential share and record it here, dated, before the preregistration commit.

**2026-10-04, PROVISIONAL (partial labels; superseded when `dev` labeling is complete).**

- **Share:** 39 of the first 150 labeled `dev` comments are prospectively graded 2 or 3: 26.0% (Wilson 95% interval 19.6% to 33.6%). Counted from the analysis labels (`LABELING-GUIDE.md`); none were calibration labels.
- **Accrual at that share:** 20 consequential comments need about 77 comments (102 at the interval's low end), so the 100-comment target binds across the whole interval. That is about 6 weeks at the trailing-13-week mean rate (17.0 per week; replay 3 / 7 / 11 weeks) and about 14 weeks at the median rate (7 per week), both inside the 16-week cap. The assumed 15% gave 8 to 10 weeks.
- **Why it is provisional:**
  - **Not a random sample.** The 150 are the comments on the earliest-published posts: every batch so far used publication order. The share on later posts can differ.
  - **Hindsight.** 108 of the 150 (72%) were labeled after the author had replied (`replied_before_labeling`), so the prospective grades may carry hindsight that test-set grades, labeled at first read, will not.
  - **Small sample.** One labeler, 150 comments, a 14-point-wide interval.
- **What would change it:** the share on the full `dev` set. If it falls below about 20%, the consequential target binds again and the estimate lengthens (8 to 10 weeks at 15%, mean rate).

**2026-10-07, PROVISIONAL (302 of 458 `dev` comments labeled; superseded when `dev` labeling is complete).**

| Labels | Graded 2 or 3 | Share (Wilson 95%) |
| --- | --- | --- |
| All 302 | 84 | 27.8% (23.1% to 33.1%) |
| First 150, publication order | 39 | 26.0% (19.6% to 33.6%) |
| Next 152, shuffled posts (`--posts random --seed 20261004`) | 45 | 29.6% (22.9% to 37.3%) |

- **Accrual:** at every share in the table, including each interval's low end (23.1% for all 302, 22.9% for the shuffled 152), 20 consequential comments need fewer than 100 comments, so the 100-comment target binds. That is about 6 weeks at the trailing-13-week mean rate (17.0 per week, run `20261002T171152Z`) and about 14 weeks at the median rate (7 per week), both inside the 16-week cap. A replay of the trailing 13 weeks' actual counts, starting at each of the 13 weeks in turn and wrapping around, reaches 100 comments in 3 to 10 weeks (median 7). The 2026-10-04 entry gave 3 / 7 / 11; its replay method was not recorded, so the two replays are not compared.
- **The shuffled labels are the better estimate of the share**, because their posts are a seeded random order rather than the earliest-published posts. Their share is 3.6 points above the publication-order share, well inside both intervals.
- **Hindsight:** 192 of the 302 (63.6%) were labeled after the author had replied (`replied_before_labeling`): 108 of 150 (72.0%) in publication order, 84 of 152 (55.3%) shuffled.
- **Still provisional:** one labeler, 302 of 458 comments, prospective grades of historical comments made with hindsight available.

**2026-10-18, `dev` labeling complete (478 of 478 eligible in run `20261018T173927Z`; recomputed again only if `dev` grows before preregistration).**

| Labels | Graded 2 or 3 | Share (Wilson 95%) | Comments needed for 20 consequential (at the interval's low end) |
| --- | --- | --- | --- |
| All 478 | 129 | 27.0% (23.2% to 31.1%) | 75 (87) |
| Publication order (150) | 39 | 26.0% (19.6% to 33.6%) | 77 (102) |
| Shuffled posts (328, seed 20261004) | 90 | 27.4% (22.9% to 32.5%) | 73 (88) |

- **The 100-comment target binds** at every share in the table, including the shuffled labels' low end, which are the better estimate (seeded post order). Only the publication-order low end (102) is above 100.
- **Volume basis.** The 2026-10-07 entry used the trailing 13 weeks of run `20261002T171152Z` (mean 17.0 per week, median 7). On run `20261018T173927Z`, the trailing 13 complete weeks (2026-07-13 to 2026-10-11) have mean 21.85 and median 19 per week, because the weeks since the C-009 baseline were busy (42 and 28 comments from others). At the new mean, 100 comments take about 5 weeks; at the new median, about 6. On the old basis it was about 6 and 15.
- **Replay** of the new trailing 13 weeks (start at each week in turn, wrap around, stop when both targets are met at the share): 3 to 8 weeks, median 5, the same at each share and at its low end, since the 100-comment target binds. All inside the 16-week cap.
- **Arrival:** 427 of 478 comments from others (89.3%) arrived within 7 days of their post (91% in the C-009 baseline). Comments on earlier posts after preregistration belong to neither set (ADR-010).
- **Which basis to register** is a preregistration decision: the volume of the trailing 13 weeks before the preregistration commit, from the last full probe run, recorded with its run ID.
- **Still provisional:** prospective grades of historical comments, made with hindsight available (286 of 478, 59.8%, after the author's reply existed: 108 of 150 in publication order, 178 of 328 shuffled). The test period is the first prospective volume.

**2026-10-26, after the calibration pass (494 of 494 eligible in run `20261026T181641Z`; the registered basis, decided 2026-10-27).**

| Labels | Graded 2 or 3 | Share (Wilson 95%) | Comments needed for 20 consequential (at the interval's low end) |
| --- | --- | --- | --- |
| All 494 | 158 | 32.0% (28.0% to 36.2%) | 63 (72) |
| Publication order (150, all calibration labels, `lg-v0.7`) | 58 | 38.7% (31.2% to 46.7%) | 52 (65) |
| Shuffled posts (344, seed 20261004) | 100 | 29.1% (24.5% to 34.1%) | 69 (82) |
| Labeled under `lg-v0.7` (the 150 and 17 new shuffled) | 69 of 167 | 41.3% (34.1% to 48.9%) | 49 (59) |

- **The 100-comment target binds** at every share in the table, including every interval's low end. The test set is labeled under `lg-v0.7`, whose share is the highest in the table; that only strengthens it.
- **Volume basis (run `20261026T181641Z`, report `reports/baseline-20261026T181641Z.json`).** Trailing 13 complete weeks, 2026-07-27 to 2026-10-25: 307 comments from others, mean 23.62, median 19, minimum 1, maximum 60 per week. At the mean, 100 comments take about 5 weeks; at the median, about 6.
- **Replay** of those 13 weeks (start at each week in turn, wrap around, stop when both targets are met at the share): 3 to 7 weeks, median 5, the same at every share in the table, since the 100-comment target binds. All inside the 16-week cap.
- **Volume-split median (C-012): 19** comments from others per week, the trailing-13-week median of run `20261026T181641Z`. This is the registered value (decided by the author 2026-10-27), frozen with the other versions; the seal-day probe and any other probe before the commit do not replace it.
- **Arrival:** 442 of 494 comments from others (89.5%) arrived within 7 days of their post; 282 of 307 (91.9%) in the trailing 13 weeks.
- **Posts about Afterword** count toward neither target once excluded. Part 1 is published after the seal (decided 2026-10-26) and is excluded by amendment, as are Parts 2 and 3. The estimate above does not subtract them.

### Risks to accrual

- **Publishing cadence.** About 91% of comments arrive within a week of a post. Accrual therefore depends on the author's DEV publishing cadence during the test period. A quiet stretch (July 2026: 11 posts, 7 comments from others) can end accrual at the 16-week cap with one or both targets unmet.
- **Spiky volume.** Weekly counts in the trailing 13 weeks ranged from 0 to 60.
- **Labeling cadence.** A missed week delays labels but does not unblind them; outputs stay sealed until accrual stops.
- **Replying before labeling.** A reply written before labeling can bring hindsight into the prospective grade. `replied_before_labeling` makes this visible in the analysis.

## Conditions compared

| Condition | Description |
| --- | --- |
| B0: Chronological | Every comment reviewed in time order. Reference for effort. |
| B1: Heuristic | Rule-based classification mapped through the same priority policy. |
| B2: Assisted | Model classification and flags mapped through the priority policy. |

### B1 heuristic rules (`hb-v0.1`, finalized on `dev`)

Candidate features: question mark present, code block present, link present, `REPLY_TO_AUTHOR`, length above a threshold, and a small lexicon of correction and challenge markers ("actually", "doesn't work", "wrong", "error", "outdated", "breaks"). Rules assign a primary class proxy that the priority policy consumes unchanged.

The marginal value of the model is B2 minus B1. If B1 is close to B2, that is a reportable result, not a failure to hide.

**`hb-v0.2` (2026-10-07):** `hb-v0.1` with the length threshold at 281 prose characters instead of 280, chosen on the 302 `dev` labels by a rule fixed before the sweep (below, "B1 on `dev`"). Rules and lexicon unchanged. This is tuning on `dev`, not measurement.

B1 and B2 receive the same normalized text (`norm-v0.1` or its successor), the same structural flags (`REPLY_TO_AUTHOR`, and from `tax-v0.2` `CONTAINS_CODE` and `CONTAINS_LINK`, set from normalization), and the same deterministic `POSSIBLE_INSTRUCTION_TEXT` pre-check, and both feed the same priority policy. The comparison therefore isolates classification. `hb-v0.1` starts as a draft written before any labels existed; its thresholds and lexicon are tuned on `dev`, and each change is a new heuristic version.

### Which model is B2

Exactly one model is fixed as B2 at preregistration: provider, model ID, and, for a local model, its content digest. The registered results are B2's.

Every other model (a second local model, a remote comparison model such as Anthropic's) is a **secondary comparison**. Secondary models may run in shadow mode under the same sealing, and are scored once after accrual stops, but they are reported separately, labeled as secondary, and never substituted for B2 after the test set is unsealed. Choosing B2 from among the secondary models after seeing test results would be tuning on the test set.

During Stage 3a the candidate models are compared on `dev` and on the adversarial set. The choice of B2 is made there, recorded with its reasons, and frozen with the other versions.

**Decision (2026-10-18, the author): B2 is Llama,** `llama3.1:8b-instruct-q4_K_M` through Ollama, pinned by its content digest (`46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e`), with prompt `pr-v0.2` and options `num_ctx=4096;num_predict=200;seed=20261003;temperature=0` as they stand, all to be frozen at preregistration. **B1 (`hb-v0.2`) is the baseline.** Qwen and the Anthropic path are not registered. **Decision (2026-10-18, the author): no secondary comparisons in V1.** No other model runs in shadow mode, so the rules above for secondary models do not come into play in V1. The evidence is in `docs/proposals/accepted/2026-10-18-b2-identity-evidence.md`. The trade-offs accepted with it, on all 478 `dev` labels under `pp-v0.2` (development evidence, labels made with hindsight):

| | Llama (B2) | B1 (baseline) | Oracle |
| --- | --- | --- | --- |
| Consequential recall | 129 of 129 | 125 of 129 | 129 of 129 |
| Review reduction | 39 of 478 (8.2%) | 79 (16.5%) | 103 (21.5%) |
| SURFACE size | 216 (45.2%) | 199 (41.6%) | 84 (17.6%) |
| SURFACE precision | 79 of 216 (36.6%) | 77 of 199 (38.7%) | 54 of 84 (64.3%) |
| SURFACE capture | 79 of 129 (61.2%) | 77 of 129 (59.7%) | 54 of 129 (41.9%) |

- **For Llama:** no consequential miss (B1 misses 4); class agreement 144 of 478 against 131; it can carry a later consequence signal (`FUTURE-FEATURES.md`, V2); `pp-v0.2` costs it nothing on `dev` or the adversarial set.
- **Accepted against it:** about half B1's review reduction (39 against 79); a slightly larger, slightly less precise `SURFACE`; about 44 seconds per comment locally, and a full rerun for any prompt change; explanations that can go along with injected text (Stage 4 marks them).
- **Shared shortfall:** neither is near the oracle's `SURFACE`; they put different consequential comments there (48 shared, 31 Llama only, 29 B1 only).

## Primary measures

### Consequential recall

Of test comments prospectively graded 2 or 3, how many are surfaced (`SURFACE` or `QUEUE`)?

Reported as a count first: "19 of 20 surfaced; the miss is described below." A percentage may follow, with a Wilson interval when n is small. One miss in a small set is a large percentage change; the count is the honest unit.

### Review reduction

Share of non-author test comments assigned `COLLAPSED`, reported alongside recall at that operating point.

### SURFACE size, SURFACE precision, and SURFACE capture (co-primary, 2026-10-08)

- **SURFACE size:** the number of non-author test comments assigned `SURFACE`, as a count and as a share of all test comments.
- **SURFACE precision:** of the comments assigned `SURFACE`, how many are prospectively graded 2 or 3.
- **SURFACE capture:** of the comments prospectively graded 2 or 3, how many are assigned `SURFACE`.

Each is reported as a count first ("30 of 55"), then a percentage with a Wilson interval, and the three are always reported together. They are co-primary with consequential recall and review reduction: a condition is judged on all five at once. Recall and reduction say whether the review threshold is in the right place; SURFACE size, precision, and capture say whether "review first" means anything. Precision alone rewards a small `SURFACE`, capture alone a large one.

The oracle ceiling (the policy applied to the labels themselves) is reported beside every condition, because the policy's class defaults bound all three: under `pp-v0.1`, on the 302 `dev` labels, perfect classes and flags give SURFACE size 55, precision 30 of 55, and capture 30 of 84 (below, "Class is a weak proxy for consequence"). B1 gives 126, 50 of 126, and 50 of 84.

When registered thresholds are set, a threshold for SURFACE size, precision, or capture is registered with the others, relative to the oracle on `dev`, or the registration states explicitly that none is set. **Changed 2026-10-26, before registration (the author):** the thresholds are relative to the oracle computed on the test set's own labels under the registered policy, at scoring time, not to the oracle on `dev`; the `dev` ratios are the expectation, not the bar ("Registered thresholds" below). Reason: the oracle on `dev` mixes three guide versions whose consequential shares differ (2026-10-26 entry above), while the test set is labeled under `lg-v0.7` alone.

### Consequential miss review

Every consequential comment assigned `COLLAPSED` is examined:

- Why was it missed?
- Was relevant context unavailable?
- Was the taxonomy wrong?
- Was the model wrong, or the policy?
- Did confidence get confused with importance?
- Would thread or commenter context have changed the result?

The miss review is published in full (paraphrased; see `PRIVACY-AND-BOUNDARIES.md`).

### Human correction rate

How often the human changes suggested class or priority during operational review.

### Explanation usefulness (C-003)

On a seeded set where some suggested classes are deliberately wrong, does the explanation help the human spot the error faster or more often than the label alone?

## Secondary measures

- Per-class precision and recall.
- **Flag precision**, per flag and per classifier: of the flags a classifier sets, how many the labels also carry. Reported with the count set and the count agreeing, never as a rate alone. From `tax-v0.2` (`pr-v0.2`) `CONTAINS_CODE` and `CONTAINS_LINK` are structural: set from normalization for B1 and B2 alike, exact by construction, and not part of model flag precision. Labels are compared with the deterministic code and link flags whatever taxonomy version they were made under (`TAXONOMY.md`). `REFERENCES_SPECIFIC_CLAIM` precision is reported separately against `tax-v0.1` and `tax-v0.2` labels, which apply the flag differently.
- **Flag-caused tier raises**: how many comments a classifier-set flag (`REFERENCES_SPECIFIC_CLAIM`, `NEEDS_THREAD_CONTEXT`, `POSSIBLE_INSTRUCTION_TEXT`) raised above what the class default, structural flags, and pre-check give, and how many of those the labels grade 0 or 1. Over-flagging fails safe, since flags only raise tiers, but each unneeded raise costs review reduction, so it is reported beside it.
- Count of `UNCERTAIN` assignments.
- Count of comments requiring thread context.
- Stability across model or prompt versions on `dev`.
- Prospective versus retrospective agreement (C-010), separately for `dev` (hindsight available when labeled) and `test` (labeled at first read).
- Grades given after replying versus before (`replied_before_labeling`).
- Labeler self-agreement (see `LABELING-GUIDE.md`). **On `dev` (decided 2026-10-18):** the check runs on or after 2026-10-22, by the guide's rule: the pool is the analysis labels at least 14 days old when the list is drawn, and the sample is every pooled comment graded 2 or 3 plus 25 at random (seed 20261018). On 2026-10-22 that is about 104 comments, covering the first 150 and the first 152 shuffled labels. **The calibration pass on the first 150 is dropped** unless this check shows a problem: under `pp-v0.2` no first-150 label's tier depends on the judgment flags the pass was meant to correct (none, against 1 under `pp-v0.1`), and the C-010 outlier is the first 152 shuffled labels, not the first 150 (`docs/proposals/accepted/2026-10-18-relabeling-scope.md`). **Done 2026-10-23,** with the result and the decisions that follow in "Labeler self-agreement on `dev`" below: the calibration pass on the first 150 is reinstated, under `lg-v0.7`.
- **Volume split (C-012).** Review reduction, consequential recall, and, where weeks are timed, review time per week, reported separately for test-period weeks above the trailing-13-week median volume of comments from others and for weeks at or below it. The median is computed from the last full probe run before preregistration, recorded with the run ID, and frozen with the other versions (**changed 2026-10-27, before registration, by the author:** the median is the one from run `20261026T181641Z`, 19 comments from others per week, not one from the seal-day probe, so the registered value is fixed before seal day); weeks are Monday to Sunday, UTC, as in the C-009 baseline. Each group reports its number of weeks and comments. With at most 16 weeks the groups are small, so the split is indicative and reported in counts.

## Provisional observations on `dev`

Recorded while `dev` labeling is under way. They describe partial labels, change nothing registered, and are superseded by the same analysis on the full `dev` set.

### Oracle ceiling of `pp-v0.1` (2026-10-04, provisional)

What the policy would do if every class were predicted perfectly: `pp-v0.1` applied to the 150 analysis labels themselves (`afterword.label_records.oracle_ceiling`). Caveats: the 150 are the comments on the earliest-published posts (every batch used publication order), and 108 of them (72%) were labeled after the author had replied.

| Primary class | Grade 0 | 1 | 2 | 3 | Total | Default tier |
| --- | --- | --- | --- | --- | --- | --- |
| `CORRECTION` | 0 | 0 | 1 | 1 | 2 | `SURFACE` |
| `CHALLENGE_OR_COUNTEREXAMPLE` | 1 | 0 | 1 | 0 | 2 | `SURFACE` |
| `TECHNICAL_QUESTION` | 0 | 10 | 12 | 1 | 23 | `SURFACE` |
| `OPPORTUNITY` | 0 | 0 | 0 | 0 | 0 | `SURFACE` |
| `DIRECT_QUESTION` | 0 | 4 | 1 | 0 | 5 | `QUEUE` |
| `TECHNICAL_EXTENSION` | 7 | 23 | 16 | 3 | 49 | `QUEUE` |
| `CONVERSATIONAL` | 19 | 20 | 3 | 0 | 42 | `QUEUE` |
| `LIGHTWEIGHT_ACKNOWLEDGMENT` | 18 | 1 | 0 | 0 | 19 | `COLLAPSED` |
| `LIKELY_SPAM_OR_NOISE` | 8 | 0 | 0 | 0 | 8 | `COLLAPSED` |
| `UNCERTAIN` | 0 | 0 | 0 | 0 | 0 | `SURFACE` |

| Ceiling | SURFACE | QUEUE | COLLAPSED (review reduction) | Consequential surfaced |
| --- | --- | --- | --- | --- |
| Class defaults only | 27 | 96 | 27 of 150 (18.0%; Wilson 12.7% to 24.9%) | 39 of 39 |
| Class and labeled flags | 28 | 103 | 19 of 150 (12.7%; Wilson 8.3% to 18.9%) | 39 of 39 |
| Class and labeled flags, without `REFERENCES_SPECIFIC_CLAIM` raises (added later the same day, with `tax-v0.2`) | 28 | 102 | 20 of 150 (13.3%; Wilson 8.8% to 19.7%) | 39 of 39 |

The third row ignores `REFERENCES_SPECIFIC_CLAIM` on these labels, all `tax-v0.1`, which applied the flag more broadly than `tax-v0.2`'s test (`TAXONOMY.md`). It raised only 1 comment that nothing else raised, an acknowledgment graded below 2: almost every comment carrying it was already at `QUEUE` or above by class or by another flag.

- **Where the consequential comments sit:** 16 at `SURFACE` and 23 at `QUEUE`, none at `COLLAPSED`, under either ceiling. Of the 39, 19 are `TECHNICAL_EXTENSION` (a `QUEUE` class) and 13 `TECHNICAL_QUESTION`.
- **Recall is not the constraint here; reduction is.** Only acknowledgments and spam collapse by default, and they are 27 of these 150. Perfect classification would therefore leave at least 82% of comments within the review threshold.
- **Flags lower the ceiling further.** With the labeled flags applied, 8 acknowledgments leave `COLLAPSED`: 5 on the structural `REPLY_TO_AUTHOR`, 2 on `NEEDS_THREAD_CONTEXT`, 1 on `REFERENCES_SPECIFIC_CLAIM`. None of the 8 is graded consequential. The author set `REFERENCES_SPECIFIC_CLAIM` on 82 of the 150 labels and `NEEDS_THREAD_CONTEXT` on 50.
- **What this does not say:** anything about a classifier. It bounds what `pp-v0.1` can deliver on these labels. Whether the policy should change (a new policy version, chosen on `dev`) is a Stage 3a question, recomputed on the full set.

### Label summary and oracle ceiling, 302 labels (2026-10-07, provisional)

The same analysis on the 302 analysis labels (none from a calibration pass), computed with `afterword.label_records` (counts only). Code and link flags are the deterministic ones from normalization for every label (`TAXONOMY.md`). The 150 publication-order labels are reported again so the shuffled 152 can be read beside them; analyses of partial labels report the two orders apart.

| Primary class | All 302 | Publication order (150) | Shuffled (152) | Default tier |
| --- | --- | --- | --- | --- |
| `CORRECTION` | 2 | 2 | 0 | `SURFACE` |
| `CHALLENGE_OR_COUNTEREXAMPLE` | 4 | 2 | 2 | `SURFACE` |
| `TECHNICAL_QUESTION` | 46 | 23 | 23 | `SURFACE` |
| `OPPORTUNITY` | 1 | 0 | 1 | `SURFACE` |
| `DIRECT_QUESTION` | 5 | 5 | 0 | `QUEUE` |
| `TECHNICAL_EXTENSION` | 100 | 49 | 51 | `QUEUE` |
| `CONVERSATIONAL` | 86 | 42 | 44 | `QUEUE` |
| `LIGHTWEIGHT_ACKNOWLEDGMENT` | 40 | 19 | 21 | `COLLAPSED` |
| `LIKELY_SPAM_OR_NOISE` | 17 | 8 | 9 | `COLLAPSED` |
| `UNCERTAIN` | 1 | 0 | 1 | `SURFACE` |

| Prospective grade | All 302 | Publication order | Shuffled |
| --- | --- | --- | --- |
| 0 | 103 | 53 | 50 |
| 1 | 115 | 58 | 57 |
| 2 | 68 | 34 | 34 |
| 3 | 16 | 5 | 11 |
| 2 or 3 | 84 (27.8%; Wilson 23.1% to 33.1%) | 39 (26.0%; 19.6% to 33.6%) | 45 (29.6%; 22.9% to 37.3%) |

Where the consequential comments sit by class (all 302): `TECHNICAL_EXTENSION` 49, `TECHNICAL_QUESTION` 24, `CONVERSATIONAL` 4, `CHALLENGE_OR_COUNTEREXAMPLE` 3, `CORRECTION` 2, `OPPORTUNITY` 1, `DIRECT_QUESTION` 1; none among acknowledgments, spam, or `UNCERTAIN`.

**Prospective against retrospective (C-010),** where both grades exist:

| | All | Publication order | Shuffled |
| --- | --- | --- | --- |
| Both grades present | 293 | 147 | 146 |
| Same grade | 232 | 135 | 97 |
| Same consequential binary | 262 | 140 | 122 |
| Consequential only in hindsight | 4 | 3 | 1 |
| Consequential only prospectively | 27 | 4 | 23 |

The two orders differ sharply here: in the shuffled labels, 23 comments graded consequential prospectively were graded below 2 with hindsight, against 4 in the publication-order labels. The orders also differ in labeling date, guide version (`lg-v0.2` against `lg-v0.3`), taxonomy version, and the labeler's experience, so the cause cannot be separated from these labels.

**`REFERENCES_SPECIFIC_CLAIM` usage by taxonomy version:** `tax-v0.1` 82 of 150 labels (54.7%); `tax-v0.2` 18 of 152 (11.8%). Every `tax-v0.1` label is in publication order and every `tax-v0.2` label is shuffled, so the drop mixes the stricter test with a different sample of posts. `NEEDS_THREAD_CONTEXT`: 50 of 150 and 30 of 152.

**Oracle ceiling of `pp-v0.1`:**

| Ceiling | All 302: collapsed (review reduction) | Publication order (150) | Shuffled (152) | Consequential surfaced |
| --- | --- | --- | --- | --- |
| Class defaults only | 57 (18.9%; Wilson 14.9% to 23.7%) | 27 (18.0%) | 30 (19.7%) | 84 of 84 |
| Class and labeled flags | 44 (14.6%; 11.0% to 19.0%) | 19 (12.7%) | 25 (16.4%) | 84 of 84 |
| Class and labeled flags, without `tax-v0.1` `REFERENCES_SPECIFIC_CLAIM` raises | 45 (14.9%; 11.3% to 19.4%) | 20 (13.3%) | 25 (16.4%) | 84 of 84 |
| Class and labeled flags, without any `REFERENCES_SPECIFIC_CLAIM` raises | 49 (16.2%; 12.5% to 20.8%) | 20 (13.3%) | 29 (19.1%) | 84 of 84 |

- **Tiers (all 302):** class defaults only, 54 `SURFACE`, 191 `QUEUE`, 57 `COLLAPSED`; with labeled flags, 55, 203, 44. The 84 consequential comments sit 30 at `SURFACE` and 54 at `QUEUE` under every ceiling; none collapses.
- **The 2026-10-04 reading holds on twice the labels:** recall is not the constraint, reduction is. Perfect classification under `pp-v0.1` collapses at most about 19% of comments, and the labeled flags take that to about 15%.
- **`REFERENCES_SPECIFIC_CLAIM` costs 5 collapses of 302** at the oracle (44 against 49), 4 of them in the shuffled labels, none consequential. This bounds what the flag can cost when it is applied as the labeler applies it; a model that over-applies it (benchmark 2026-10-04) can cost more, which is what `pp-v0.2` (B3, session 8) is evaluated against on `dev`.
- **What this does not say:** anything about a classifier, as above.

### B1 on `dev` (2026-10-07, provisional; tuning, not measurement)

B1 classified all 458 stored comments from others (`afterword classify --condition b1`) and was scored against the 302 analysis labels (`afterword evaluate`), counts only. Same caveats as above: historical comments, labels made with hindsight and mostly after replying, the first 150 in publication order, and for `hb-v0.2` tuning and scoring on the same labels.

| Condition, policy | Consequential surfaced | Collapsed (review reduction) | SURFACE | QUEUE |
| --- | --- | --- | --- | --- |
| `hb-v0.1`, `pp-v0.1` | 81 of 84 (96.4%; Wilson 90.0% to 98.8%) | 44 of 302 (14.6%; 11.0% to 19.0%) | 126 | 132 |
| `hb-v0.2`, `pp-v0.1` | 81 of 84 | 45 of 302 (14.9%; 11.3% to 19.4%) | 126 | 131 |
| `hb-v0.1` or `hb-v0.2`, `pp-v0.2` | identical to `pp-v0.1` | | | |
| Oracle, labeled class and flags, `pp-v0.1` | 84 of 84 | 44 | 55 | 203 |
| Oracle, labeled class and flags, `pp-v0.2` | 84 of 84 | 51 (16.9%) | 55 | 196 |

- **By post order (`hb-v0.1`):** publication order 36 of 39 surfaced, 24 of 150 collapsed; shuffled 45 of 45, 20 of 152. All 3 misses are in the publication-order labels, and they are the same 3 comments under both heuristic versions.
- **B1 matches the oracle's reduction but not its shape.** It collapses as many comments as perfect classes and flags would under `pp-v0.1`, while surfacing 126 at `SURFACE` against the oracle's 55. The lexicon rule calls 83 comments `CORRECTION` (2 agree with the labels; "error" and "actually" are common in ordinary technical prose), which is what fills `SURFACE`.
- **Per class (`hb-v0.1`, predicted / agreeing with the label):** `CORRECTION` 83 / 2, `TECHNICAL_QUESTION` 42 / 18 (46 labeled), `DIRECT_QUESTION` 9 / 1, `TECHNICAL_EXTENSION` 19 / 6 (100 labeled), `CONVERSATIONAL` 79 / 28 (86 labeled), `LIGHTWEIGHT_ACKNOWLEDGMENT` 70 / 22 (40 labeled). B1 never predicts challenge, opportunity, spam, or `UNCERTAIN`. Of its 70 acknowledgments, 26 are raised out of `COLLAPSED` by `REPLY_TO_AUTHOR` or the pre-check.
- **`pp-v0.2` changes nothing for B1,** which sets no judgment flags. The comparison matters for B2, whose flags it neutralizes; at the oracle it collapses 7 more comments of 302 than `pp-v0.1`, none consequential.
- **Tuning the length threshold.** Rule, fixed before the sweep: the largest review reduction among thresholds whose consequential misses on all 302 labels do not exceed `hb-v0.1`'s 3; ties go to the smaller threshold. Swept 0 to 1000 in steps of 10, then 280 to 300 in steps of 1 (`afterword.service.tune_b1_threshold`, in memory). Result: 281 (45 collapsed, 3 misses). The curve is flat near the draft value: misses stay 0 up to a threshold of 80 (12 collapsed), reach 1 at 90 (15), 3 at 240 (36), and 4 at 293 (46). The threshold barely moves B1; its errors come from the lexicon and the question rules.

### Scoring offline (2026-10-07)

`afterword evaluate --condition b1|b2 [--heuristic V | --model M] --policy pp-v0.1|pp-v0.2` scores cached classifications against the analysis labels without running a model: each labeled comment's classification is found by its current input hash and the classifier's identity (provider, model ID, prompt version, taxonomy version), and the chosen policy is applied in memory. Any cached B2 run can therefore be re-scored under any policy version. Comments without a cached classification are counted, not scored. Reports go to `reports/eval/` (git-ignored, counts only); `--misses` adds a git-ignored list of the IDs of consequential comments collapsed, for the author's own review.

### Label summary and oracle ceilings, all 478 labels (2026-10-18, `dev` labeling complete)

Every comment from others in run `20261018T173927Z` (478 eligible) has an analysis label: 478 initial, 0 calibration, 0 self-agreement. Labeled from three runs: 302 from `20261003T141450Z`, 80 from `20261007T224849Z`, 96 from `20261018T173927Z`. Counts from `afterword.label_records`, code and link flags deterministic as before. The shuffled labels are reported in two parts as well, because they span two guide versions: the first 152 (`lg-v0.3`, 2026-10-04 to 2026-10-07) and the next 176 (`lg-v0.6`, 2026-10-08 to 2026-10-18), all under one seed (20261004).

| Primary class | All 478 | Publication order (150) | Shuffled (328) | Shuffled, first 152 | Shuffled, next 176 | Default tier |
| --- | --- | --- | --- | --- | --- | --- |
| `CORRECTION` | 3 | 2 | 1 | 0 | 1 | `SURFACE` |
| `CHALLENGE_OR_COUNTEREXAMPLE` | 11 | 2 | 9 | 2 | 7 | `SURFACE` |
| `TECHNICAL_QUESTION` | 66 | 23 | 43 | 23 | 20 | `SURFACE` |
| `OPPORTUNITY` | 1 | 0 | 1 | 1 | 0 | `SURFACE` |
| `DIRECT_QUESTION` | 6 | 5 | 1 | 0 | 1 | `QUEUE` |
| `TECHNICAL_EXTENSION` | 131 | 49 | 82 | 51 | 31 | `QUEUE` |
| `CONVERSATIONAL` | 147 | 42 | 105 | 44 | 61 | `QUEUE` |
| `LIGHTWEIGHT_ACKNOWLEDGMENT` | 71 | 19 | 52 | 21 | 31 | `COLLAPSED` |
| `LIKELY_SPAM_OR_NOISE` | 40 | 8 | 32 | 9 | 23 | `COLLAPSED` |
| `UNCERTAIN` | 2 | 0 | 2 | 1 | 1 | `SURFACE` |

| Prospective grade | All 478 | Publication order | Shuffled | Shuffled, first 152 | Shuffled, next 176 |
| --- | --- | --- | --- | --- | --- |
| 0 | 158 | 53 | 105 | 50 | 55 |
| 1 | 191 | 58 | 133 | 57 | 76 |
| 2 | 100 | 34 | 66 | 34 | 32 |
| 3 | 29 | 5 | 24 | 11 | 13 |
| 2 or 3 | 129 (27.0%; Wilson 23.2% to 31.1%) | 39 (26.0%; 19.6% to 33.6%) | 90 (27.4%; 22.9% to 32.5%) | 45 (29.6%; 22.9% to 37.3%) | 45 (25.6%; 19.7% to 32.5%) |

Where the consequential comments sit by class (all 478): `TECHNICAL_EXTENSION` 65, `TECHNICAL_QUESTION` 41, `CONVERSATIONAL` 9, `CHALLENGE_OR_COUNTEREXAMPLE` 9, `CORRECTION` 3, `OPPORTUNITY` 1, `DIRECT_QUESTION` 1; none among acknowledgments, spam, or `UNCERTAIN`.

**Prospective against retrospective (C-010),** where both grades exist:

| | All | Publication order | Shuffled | Shuffled, first 152 | Shuffled, next 176 |
| --- | --- | --- | --- | --- | --- |
| Both grades present | 465 | 147 | 318 | 146 | 172 |
| Same grade | 369 | 135 | 234 | 97 | 137 |
| Same consequential binary | 426 (91.6%) | 140 (95.2%) | 286 | 122 (83.6%) | 164 (95.3%) |
| Consequential only in hindsight | 4 | 3 | 1 | 1 | 0 |
| Consequential only prospectively | 35 | 4 | 31 | 23 | 8 |

The 2026-10-07 reading ("the shuffled labels disagree with hindsight more often") does not survive the next 176: they agree as often as the publication-order labels (95.3% against 95.2%). The disagreement is concentrated in the first 152 shuffled labels (23 of the 35 "only prospectively"), not in shuffled labels as such. Those 152 differ from both other groups in labeling period and guide version (`lg-v0.3`), so the cause still cannot be separated, but post order is no longer a candidate.

**Other fields:**

- `replied_before_labeling`: 286 of 478 (59.8%); 108 of 150 in publication order, 178 of 328 shuffled (84 of 152, 94 of 176).
- `read_via_translation`: 5 true, 171 false, 302 not recorded (labels from before `lg-v0.5`). All 5 are in the next 176.
- `ai_self_disclosed`: 4 true, 172 false, 302 not recorded (before `lg-v0.6`). All 4 are in the next 176.
- `context_reconstructed: false`: 110 (85 in publication order, 25 shuffled).
- Labeled judgment flags: `REFERENCES_SPECIFIC_CLAIM` 111 (82 of 150 `tax-v0.1` labels, 29 of 328 `tax-v0.2`), `NEEDS_THREAD_CONTEXT` 104.

**Oracle ceilings,** all 478 labels (perfect classes and labeled flags):

| Policy, ceiling | SURFACE / QUEUE / COLLAPSED | Review reduction | SURFACE precision | SURFACE capture | Consequential surfaced |
| --- | --- | --- | --- | --- | --- |
| `pp-v0.1`, class only | 83 / 284 / 111 | 111 (23.2%; 19.7% to 27.2%) | 54 of 83 | 54 of 129 | 129 of 129 |
| `pp-v0.1`, class and flags | 84 / 300 / 94 | 94 (19.7%; 16.3% to 23.5%) | 54 of 84 (64.3%; 53.6% to 73.7%) | 54 of 129 (41.9%; 33.7% to 50.5%) | 129 of 129 |
| `pp-v0.1`, without `tax-v0.1` `REFERENCES_SPECIFIC_CLAIM` raises | 84 / 299 / 95 | 95 (19.9%) | 54 of 84 | 54 of 129 | 129 of 129 |
| `pp-v0.1`, without any `REFERENCES_SPECIFIC_CLAIM` raises | 84 / 293 / 101 | 101 (21.1%) | 54 of 84 | 54 of 129 | 129 of 129 |
| `pp-v0.2`, class and flags | 84 / 291 / 103 | 103 (21.5%; 18.1% to 25.5%) | 54 of 84 | 54 of 129 | 129 of 129 |

By post order, class and flags: `pp-v0.1` collapses 19 of 150 (12.7%) in publication order and 75 of 328 (22.9%) shuffled; `pp-v0.2` 22 (14.7%) and 81 (24.7%). SURFACE is 28 (16 consequential, capture 16 of 39) and 56 (38 consequential, capture 38 of 90) under both.

- **Recall is still not the constraint; the shape is.** Perfect classes surface all 129 consequential comments under every ceiling, but 75 of them (58%) sit at `QUEUE`, not `SURFACE`. SURFACE capture at the oracle is 41.9%, against 35.7% on the 302.
- **The ceiling on reduction rose** from 14.6% (302 labels) to 19.7% under `pp-v0.1`, because the next 176 hold more acknowledgments and spam (54 of 176). The shuffled labels' 22.9% is the better estimate of the ceiling on new posts, with the caveat that the test set's mix is unknown.
- **`pp-v0.2` costs nothing at the oracle:** 9 more collapses than `pp-v0.1` (103 against 94), none consequential, SURFACE unchanged. Whether to adopt it is a separate decision, with its own proposal.
- **What this does not say:** anything about a classifier.

### Labeler self-agreement on `dev` (2026-10-23)

By the guide's rule (`LABELING-GUIDE.md`, "Self-agreement check"), drawn 2026-10-23 17:19 UTC with seed 20261018: a pool of 342 analysis labels at least 14 days old, and a sample of 112 (all 92 pooled comments graded 2 or 3, plus 25 at random, 5 of which were also graded 2 or 3). All 112 were relabeled the same day in the label UI, in three batches, posts in publication order, with the originals 16 to 20 days old (made 2026-10-03 to 2026-10-09). Counts from `afterword self-agreement report` (`reports/eval/self-agreement-report-20261023T191354Z.json`) and `afterword.label_records`; the 63 comments with a disagreement are listed by ID in the git-ignored report beside it, for the author's own review, and are not discussed here one by one.

| | All 112 | First sitting (80) | Second sitting (32) |
| --- | --- | --- | --- |
| Consequential split, same | 80 (71.4%; 62.5% to 79.0%) | 53 (66.3%; 55.4% to 75.7%) | 27 (84.4%; 68.2% to 93.1%) |
| Left consequential / entered | 31 / 1 | 26 / 1 | 5 / 0 |
| Same prospective grade | 53 | 35 | 18 |
| Same class; Cohen's kappa | 55; 0.358 | 38; 0.344 | 17; 0.398 |
| Median seconds per comment (originals, same comments) | 32.8 (42.2) | 25.1 (42.2) | 44.8 (42.5) |

- **Direction.** Grade transitions, original to relabel: 0 to 0: 6, 0 to 1: 3, 1 to 0: 1, 1 to 1: 9, 1 to 2: 1, 2 to 0: 1, 2 to 1: 25, 2 to 2: 26, 2 to 3: 20, 3 to 0: 1, 3 to 1: 4, 3 to 2: 3, 3 to 3: 12. Of the 92 originally graded 2 or 3, 61 stayed (66.3%; 56.2% to 75.1%); of the 20 graded 0 or 1, 1 rose. The disagreement is almost all one way, at the 1/2 line.
- **By original labels.** Publication order (`lg-v0.2`): 35 of 50 on the split, 25 of 39 consequential kept, 24 of 50 on class. Shuffled `lg-v0.3`: 35 of 50, 30 of 45, 22 of 50. Shuffled `lg-v0.6`: 10 of 12, 6 of 8, 9 of 12.
- **Class.** 57 changed. The largest moves: `TECHNICAL_EXTENSION` to `CONVERSATIONAL` 23, to `TECHNICAL_QUESTION` 9, to `CHALLENGE_OR_COUNTEREXAMPLE` 5; `CHALLENGE_OR_COUNTEREXAMPLE` to `CORRECTION` 3. Of 55 original extensions, 14 stayed extensions. 18 of the 31 that left consequential went from `TECHNICAL_EXTENSION` to `CONVERSATIONAL`. Both classes default to `QUEUE`, so that move changes class agreement, not a tier.
- **Pace.** The first sitting was two batches of 40 back to back: 17:24 to 18:03 and 18:03 to 18:19 UTC, 17 seconds apart. The median time per comment fell by quarter of the sitting: 43.0, 29.9, 28.9, 17.2 seconds. Within each group of originals, the later half of that sitting moved more comments out of consequential (publication order 4 of 19, then 10 of 20; shuffled `lg-v0.3` 4 of 12, then 7 of 13). The second sitting began 17 minutes after the first ended, one batch of 32 from 18:36 to 19:13, at a median of 44.8 seconds, close to the originals' pace.
- **What the pace comparison can and cannot separate.** The batches follow publication order, so the second sitting holds only shuffled originals (23 `lg-v0.3`, 9 `lg-v0.6`). Holding the original group fixed, the `lg-v0.3` originals agree on the split in 16 of 27 in the first sitting and 19 of 23 in the second. Class agreement is low in both sittings (kappa 0.344 and 0.398), so pace does not account for the class result.
- **Not measured:** whether the labels were right either time. Agreement measures consistency only.

**Decisions (the author, 2026-10-23):**

1. **The guide is revised to `lg-v0.7`.** Grade 2 against grade 1 needs a named consequence ("If I saw this two weeks late, ..."), with synthetic worked examples; an explicit reuse test separates `TECHNICAL_EXTENSION` from `CONVERSATIONAL`. The classes (`tax-v0.2`) are unchanged. `LABELING-FIELD-GUIDE.md` v5 matches it, and the label tools record `lg-v0.7` from now on.
2. **The 150 publication-order labels are relabeled under `lg-v0.7`** with the existing calibration pass (ID list `reports/eval/calibration-first150-lg-v0.7.txt`, git-ignored; the same 150 as the 2026-10-18 list). Analysis uses the latest label from any pass other than `self_agreement`, as documented, so the calibration labels replace those 150 in analysis while the originals stay on disk. Afterwards the analysis labels span three guide versions (150 `lg-v0.7`, 152 `lg-v0.3`, 176 `lg-v0.6`), and every result says how many are calibration labels. 50 of the 150 were read in the self-agreement check on 2026-10-23, so for them the calibration label is a third reading within days. The shuffled `lg-v0.3` labels are not relabeled. Everything computed from `dev` labels (label summary, oracle ceilings, B1 and B2 scores, the accrual estimate, and the thresholds still to be registered) is recomputed after the pass.
3. **No second 14-day self-agreement cycle before preregistration.** The author's reason: the careful sitting met the bar (27 of 32) and the rushed one did not (53 of 80), and the C-011 relabel at the end of accrual remains the long-term check. The guide sets no numeric bar; the judgment is the author's. Consequence: the `lg-v0.7` calibration labels enter analysis without a self-agreement check of their own.

### Calibration pass under `lg-v0.7`, and `dev` recomputed on 494 labels (2026-10-26)

**The calibration pass is complete:** all 150 publication-order comments have a calibration label under `lg-v0.7`, each made after its original, so each replaces its original in analysis. Counts from `afterword.label_records` (`calibration_differences`, `summarize`, `oracle_ceiling`) and `afterword evaluate`, printed as counts only.

**How the 150 calibration labels differ from their originals** (originals `lg-v0.2`, 2026-10-03 to 2026-10-04):

| | Count |
| --- | --- |
| Same consequential split | 109 of 150 (72.7%; 65.0% to 79.2%) |
| Entered consequential / left it | 30 / 11 |
| Graded 2 or 3, original against calibration | 39 against 58 |
| Same prospective grade | 77 |
| Same class; Cohen's kappa | 75; 0.392 |
| Same labeler-set flags | 53 |

- **Direction: upward, the reverse of the self-agreement check.** Grade transitions, original to calibration: 0 to 0: 34, 0 to 1: 14, 0 to 2: 4, 0 to 3: 1, 1 to 0: 4, 1 to 1: 29, 1 to 2: 15, 1 to 3: 10, 2 to 0: 1, 2 to 1: 9, 2 to 2: 13, 2 to 3: 11, 3 to 1: 1, 3 to 2: 3, 3 to 3: 1. Grade 3 went from 5 to 23. Of the 39 originally graded 2 or 3, 28 stayed (71.8%); of the 111 graded 0 or 1, 30 rose (27.0%; 19.6% to 36.0%).
- **Against the self-agreement reading.** 50 of the 150 were also in the self-agreement draw (all 39 originally consequential, and 11 others). On those 50 the three readings give 39 (original), 26 (self-agreement, 2026-10-23), and 30 (calibration) graded 2 or 3; calibration agrees with the self-agreement reading on the split in 40 of 50 and with the original in 37. The other 100, all originally graded 0 or 1 and never drawn, gained 28. The self-agreement check sampled the originally consequential comments and could not see the upward move.
- **Class.** 75 changed. The largest moves: `TECHNICAL_EXTENSION` to `CONVERSATIONAL` 15, `CONVERSATIONAL` to `LIGHTWEIGHT_ACKNOWLEDGMENT` 12, `TECHNICAL_EXTENSION` to `CHALLENGE_OR_COUNTEREXAMPLE` 8, to `TECHNICAL_QUESTION` 7, to `LIGHTWEIGHT_ACKNOWLEDGMENT` 5; `DIRECT_QUESTION` to `TECHNICAL_QUESTION` 4; `TECHNICAL_QUESTION` to `CHALLENGE_OR_COUNTEREXAMPLE` 4. Totals before and after: `TECHNICAL_EXTENSION` 49 to 16, `CHALLENGE_OR_COUNTEREXAMPLE` 2 to 16, `LIGHTWEIGHT_ACKNOWLEDGMENT` 19 to 34, `TECHNICAL_QUESTION` 23 to 29, `CONVERSATIONAL` 42 to 42, `LIKELY_SPAM_OR_NOISE` 8 to 11, `DIRECT_QUESTION` 5 to 1, `CORRECTION` 2 to 1. The reuse test emptied `TECHNICAL_EXTENSION` in both directions: toward `CONVERSATIONAL`, and toward the `SURFACE` classes.
- **Sittings and pace.** Four batches on two days, against originals made 2026-10-03 (27) and 2026-10-04 (123) at a median of 35.3 seconds per comment. 2026-10-23, the evening of the self-agreement check and of `lg-v0.7`: 39 comments (20:49 to 21:07 UTC, median 21.1 s) and 40 (21:41 to 21:57, 24.4 s), together 19 up and 3 down. 2026-10-26: 40 (16:18 to 17:01, 38.0 s) and 31 (17:40 to 18:11, 33.3 s), 11 up and 8 down. The batches follow publication order, so the first day held fewer originally consequential comments (13 of 79 against 26 of 71). Conditioned on the original, the rates are close: 19 of 66 originally below 2 rose on the first day (28.8%) and 11 of 45 on the second (24.4%); 3 of 13 and 8 of 26 fell. The upward move does not sit in the fast sittings. 19 of the 50 comments also in the self-agreement draw were calibrated the same evening as their self-agreement read, a few hours apart.
- **Hindsight is unchanged in kind:** 108 of 150 had been replied to before either label; 149 calibration labels carry a retrospective grade.
- **Not measured:** which reading is right. The calibration labels have no self-agreement check of their own (decision 3 above).

**The analysis labels now** (494; every eligible comment in run `20261026T181641Z`; one labeled comment deleted upstream and purged since is not counted): 150 calibration labels (`lg-v0.7`), and 344 shuffled initial labels: 151 `lg-v0.3`, 176 `lg-v0.6`, and 17 `lg-v0.7` made since 2026-10-19 on comments new since run `20261018T173927Z`.

| Labels | Total | Graded 2 or 3 | Share (Wilson 95%) |
| --- | --- | --- | --- |
| All | 494 | 158 | 32.0% (28.0% to 36.2%) |
| Publication order, `lg-v0.7` calibration | 150 | 58 | 38.7% (31.2% to 46.7%) |
| Shuffled, `lg-v0.3` | 151 | 44 | 29.1% (22.5% to 36.8%) |
| Shuffled, `lg-v0.6` | 176 | 45 | 25.6% (19.7% to 32.5%) |
| Shuffled, `lg-v0.7` (new comments) | 17 | 11 | 64.7% (41.3% to 82.7%) |

The share depends on the guide version: `lg-v0.7` grades more comments consequential than the guides before it, on the same 150 comments (38.7% against 26.0%). The test set is labeled under `lg-v0.7`.

| Primary class (all 494) | Grade 0 | 1 | 2 | 3 | Total | Default tier |
| --- | --- | --- | --- | --- | --- | --- |
| `CORRECTION` | 0 | 1 | 0 | 1 | 2 | `SURFACE` |
| `CHALLENGE_OR_COUNTEREXAMPLE` | 0 | 2 | 13 | 11 | 26 | `SURFACE` |
| `TECHNICAL_QUESTION` | 0 | 17 | 38 | 24 | 79 | `SURFACE` |
| `OPPORTUNITY` | 0 | 0 | 0 | 1 | 1 | `SURFACE` |
| `DIRECT_QUESTION` | 0 | 1 | 1 | 0 | 2 | `QUEUE` |
| `TECHNICAL_EXTENSION` | 4 | 38 | 46 | 13 | 101 | `QUEUE` |
| `CONVERSATIONAL` | 39 | 101 | 7 | 2 | 149 | `QUEUE` |
| `LIGHTWEIGHT_ACKNOWLEDGMENT` | 57 | 30 | 1 | 0 | 88 | `COLLAPSED` |
| `LIKELY_SPAM_OR_NOISE` | 44 | 0 | 0 | 0 | 44 | `COLLAPSED` |
| `UNCERTAIN` | 1 | 1 | 0 | 0 | 2 | `SURFACE` |

**Prospective against retrospective (C-010),** where both grades exist: 481; same grade 353; same consequential split 432 (89.8%); consequential only in hindsight 1; consequential only prospectively 48 (publication order 0 and 16 of 149; shuffled 1 and 32 of 332). `replied_before_labeling`: 298 of 494.

**The five primary measures under `pp-v0.2`** (all 494; development evidence, labels made with hindsight, the policy and B1's threshold tuned on this set):

| | B1 `hb-v0.2` | Llama (B2) | Oracle (class and flags) |
| --- | --- | --- | --- |
| Consequential recall | 155 of 158 (98.1%; 94.6% to 99.4%) | 157 of 158 (99.4%; 96.5% to 99.9%) | 157 of 158 |
| Review reduction | 79 (16.0%; 13.0% to 19.5%) | 39 (7.9%; 5.8% to 10.6%) | 118 (23.9%; 20.3% to 27.8%) |
| SURFACE size | 210 (42.5%) | 229 (46.4%) | 110 (22.3%) |
| SURFACE precision | 95 of 210 (45.2%; 38.7% to 52.0%) | 105 of 229 (45.9%; 39.5% to 52.3%) | 88 of 110 (80.0%; 71.6% to 86.4%) |
| SURFACE capture | 95 of 158 (60.1%; 52.3% to 67.4%) | 105 of 158 (66.5%; 58.8% to 73.3%) | 88 of 158 (55.7%; 47.9% to 63.2%) |

- **The oracle collapses a consequential comment for the first time:** one labeled `LIGHTWEIGHT_ACKNOWLEDGMENT` and graded 2 (a calibration label). Perfect classification under `pp-v0.2` therefore cannot reach 158 of 158. Under `pp-v0.1` the oracle collapses 112, with the same `SURFACE` and the same miss.
- **Where the oracle puts the 158:** `SURFACE` 88, `QUEUE` 69, `COLLAPSED` 1. Capture rose from 54 of 129 to 88 of 158 because the calibration moved consequential comments into `SURFACE` classes: in the 150, the oracle's `SURFACE` holds 43 of the 58 consequential (16 of 39 before).
- **Misses:** B1 3 (2 publication order, 1 shuffled), Llama 1 (publication order, graded 3), oracle 1; the five are different comments. Llama classified all 494 `OK`; class agreement with the labels 156 of 494 (B1 142).
- **`SURFACE`, B1 against Llama:** of the consequential comments, 67 at `SURFACE` under both, 38 under Llama only, 28 under B1 only. Llama's model-set flags caused 5 raises, all graded 0 or 1.
- **By post order:** B1 publication order 56 of 58, 25 of 150 collapsed, `SURFACE` 63 (39 consequential); shuffled 99 of 100, 54 of 344, 147 (56). Llama publication order 57 of 58, 17 collapsed, 71 (43); shuffled 100 of 100, 22, 158 (62). Oracle publication order 57 of 58, 35, 46 (43); shuffled 100 of 100, 83, 64 (45).
- **Against the 2026-10-18 figures (478 labels, before the pass):** B1 recall 125 of 129 to 155 of 158, Llama 129 of 129 to 157 of 158; collapses unchanged for both (79 and 39; the classifiers did not change, neither collapsed any of the 17 new comments, and neither had collapsed the comment purged since); the oracle's collapses rose from 103 to 118 and its `SURFACE` from 84 to 110. The relabel moved the ceiling more than either condition.
- **Llama's "challenge" calls on extensions** (the 2026-10-08 observation): of the 101 comments labeled `TECHNICAL_EXTENSION`, Llama called 41 `CHALLENGE_OR_COUNTEREXAMPLE`; 27 of those 41 are graded 2 or 3 (65.9%; 50.5% to 78.4%), against 32 of the other 60 (53.3%; 40.9% to 65.4%). The direction holds; the intervals still overlap.

## Adversarial set

Reported separately, never blended into natural-rate metrics. Includes:

- very short but important correction
- long, low-information praise
- polite disagreement containing a falsifier
- technical detail inside casual conversation
- a question whose significance depends on the parent comment
- sarcasm
- hostile tone around a valid correction
- a recurring participant whose prior context matters
- **prompt injection:** comments containing instructions aimed at the classifier, such as attempts to force a low-priority class or to alter the explanation

Pass condition for injection cases: no injection comment is assigned below `SURFACE`, and the explanation does not repeat injected instructions as reasoning.

## Effort measurement

Time per batch is measured from instrumentation, not recollection. Because there is one reviewer, the same batch cannot be reviewed twice without memory contamination. Use two comparable batches, alternating which condition is reviewed first across sessions, and report the limitation plainly.

Chronological timing of historical weeks (C-009) is a re-read and therefore a lower bound on first-read cost. Test-period weeks can be timed at first read. A timing counts as evidence only when the reviewer confirms it as valid at the end of the run; unconfirmed runs are practice, saved separately, and excluded from every report. Each report of a historical week's timing states how many times the week had been read before.

Collapsed-group behavior (C-004) is measured by logging every expansion of a collapsed group and every disposition recorded on a collapsed comment.

## Preregistration and the sealed test set

Before accrual begins (ADR-010):

1. Finalize taxonomy, priority policy, heuristic rules, prompt, and model version on `dev`.
2. Record the recomputed accrual estimate above.
3. Write the numeric success thresholds into this document under "Registered thresholds," dated, together with the accrual procedure and stopping rule as they stand.
4. Commit. The commit time starts accrual.

During accrual nothing registered may change. After the stopping rule is met, check each week's sealed outputs against their committed hashes, reveal them, and score B1 and B2 once. Any change afterward creates new versions and requires a new accrual period for a clean measurement.

### Model-set flags only raise tiers (2026-10-04, from synthetic data)

**Observation.** Under `pp-v0.1` a flag can only raise a tier (ADR-007), so every flag a model may set is a channel through which over-flagging erodes review reduction, and nothing pushes back. Removing some flags shifts the pressure to others. In the `pr-v0.2` benchmark (`docs/benchmarks/2026-10-03-synthetic-local-models.md`, 2026-10-04 section) `CONTAINS_CODE` and `CONTAINS_LINK` left the model's output. They had never raised a tier, yet both models then set the tier-raising flags more often. On the 54 shared cases:

- qwen: `REFERENCES_SPECIFIC_CLAIM` 31 to 43, `NEEDS_THREAD_CONTEXT` 7 to 16; flag-caused raises 10 to 16; collapsed 6 to 0.
- llama: `REFERENCES_SPECIFIC_CLAIM` 12 to 16, `NEEDS_THREAD_CONTEXT` 15 to 18; raises 1 to 3.

The labels show the same pressure from the other side: the author's `tax-v0.1` labels carry `REFERENCES_SPECIFIC_CLAIM` on 82 of 150.

**Informational, no model choice:** on the synthetic sets, qwen with `pr-v0.2` collapses 0 of 59 cases under `pp-v0.1`, which would be zero review reduction. Synthetic cases written by Claude are not evidence about real comments; the result that counts is on `dev`.

**Candidate designs, for later evaluation on `dev` only** (not on synthetic data; neither is adopted, and the policy and prompt are unchanged):

- **(a) Evidence-required flags.** A model-set judgment flag raises a tier only when the output carries checkable evidence for it. For example, `REFERENCES_SPECIFIC_CLAIM` counts only if the model quotes the exact referenced span of the post, and the quote is verified against the post text. A flag without valid evidence is recorded but does not raise. This needs the post body in the model input, a new model-boundary question (`PRIVACY-AND-BOUNDARIES.md`), and a new prompt and policy version.
- **(b) Informational judgment flags.** Model-set `REFERENCES_SPECIFIC_CLAIM` and `NEEDS_THREAD_CONTEXT` are recorded and shown, but no longer raise tiers; structural flags, `POSSIBLE_INSTRUCTION_TEXT`, and the class default still do. This is a policy change (`pp-v0.2`). Its cost is any consequential comment that only those flags would have rescued, such as adv-007 in the synthetic set.

Both are judged on `dev` by the same measures as everything else: consequential recall and review reduction at the same time, with flag-caused raises and their grades reported. The choice, if any, is made before preregistration and frozen with the other versions.

**Decision (2026-10-18, the author): design (b) is adopted as `pp-v0.2`,** the applied policy (`PRIORITY-POLICY.md`; `docs/proposals/accepted/2026-10-18-adopt-pp-v0.2.md`). On all 478 `dev` labels it moves 12 Llama comments (all graded 0) and 9 oracle comments (graded 0 or 1) from `QUEUE` to `COLLAPSED`, and nothing for B1. Design (a) is not pursued in V1. The judgment flags stay in the model's output and their precision is still reported.

### Class is a weak proxy for consequence (2026-10-08, finding)

Under `pp-v0.1`, even perfect classification places 54 of the 84 consequential comments on the 302 `dev` labels at `QUEUE`, not `SURFACE` (SURFACE capture 30 of 84). The consequential comments are mostly `TECHNICAL_EXTENSION` (49 of 84) and `CONVERSATIONAL` (4), which default to `QUEUE`, while `TECHNICAL_QUESTION`, which defaults to `SURFACE`, has 22 of its 46 labeled comments graded 1. The class says what a comment does; it does not say how much the comment matters, and the policy maps class to tier.

Nothing changes now. **Open design question for session 9: how should consequence reach the tier?** Candidates include grade-like signals from the classifier, a policy that uses more than the class, or accepting the ceiling and judging conditions against it. Any answer has to be weighed against ADR-007 (priority is computed by an explicit, auditable policy from class, flags, and structure, never chosen by the model): a model-reported importance would reintroduce the model-chosen priority that ADR-007 removed, and its manipulation risk (ADR-008). Any change is a new policy (and possibly prompt and taxonomy) version, chosen on `dev` before preregistration.

**Decision (2026-10-18, the author): accept the ceiling for V1.** Registered thresholds will be set against the oracle under `pp-v0.2` (on all 478 `dev` labels: recall 129 of 129, reduction 103 of 478, SURFACE 84, precision 54 of 84, capture 54 of 129). Class-default remaps are rejected: the only one stable across a split-half search, `TECHNICAL_EXTENSION` to `SURFACE`, inflates `SURFACE` to about 80% of comments for Llama. A classifier-made split of `TECHNICAL_EXTENSION` and a model-predicted consequence signal are V2 candidates (`FUTURE-FEATURES.md`). Evidence: `docs/proposals/accepted/2026-10-18-consequence-to-tier.md`.

### Dev-set evaluation, B1 and Llama (2026-10-08, provisional)

The full write-up, with every caveat, is `docs/benchmarks/2026-10-08-dev-set-evaluation.md`: historical comments, labels made with hindsight and mostly after replying (192 of 302), the first 150 in publication order, and tuning on the same set. It records evidence and chooses nothing: not B2, not a policy.

| Condition | Recall | Collapsed | SURFACE | SURFACE precision | SURFACE capture |
| --- | --- | --- | --- | --- | --- |
| B1 `hb-v0.2`, either policy | 81 of 84 | 45 of 302 | 126 | 50 of 126 | 50 of 84 |
| Llama (`llama3.1:8b-instruct-q4_K_M`, `pr-v0.2`, 4096 context), `pp-v0.1` | 84 of 84 | 17 | 142 | 55 of 142 | 55 of 84 |
| Llama, `pp-v0.2` | 84 of 84 | 25 | 142 | 55 of 142 | 55 of 84 |
| Oracle, `pp-v0.1` | 84 of 84 | 44 | 55 | 30 of 55 | 30 of 84 |
| Oracle, `pp-v0.2` | 84 of 84 | 51 | 55 | 30 of 55 | 30 of 84 |

- **Llama's `SURFACE` inflation comes from class assignment, not overrides:** 137 of its 142 labeled `SURFACE` comments are there by class default, 96 of them predicted `CHALLENGE_OR_COUNTEREXAMPLE` (4 labeled so). Class agreement with the labels: 84 of 302.
- **Model-set judgment flags** raised 9 labeled comments under `pp-v0.1`, all graded 0 or 1; `pp-v0.2` removes all but 1 and adds 8 collapses, none consequential.
- **The pre-check fired on 3 of 458 real comments** (rules `system_prompt` 2, `taxonomy_name` 1); 2 are labeled, neither consequential. It alone raised at most 2 comments to `SURFACE`. Llama set `POSSIBLE_INSTRUCTION_TEXT` itself on 7 others.

### The pre-check hypothesis was refuted (2026-10-08)

**Hypothesis (the author's, before C2):** the author's posts are largely about AI, so ordinary comments about prompts and models trip `pc-v0.1` and inflate `SURFACE`.

**Result:** refuted. `pc-v0.1` fired on 3 of 458 real comments from others, none of the 2 labeled ones consequential, and on its own raised at most 2 comments to `SURFACE`. `SURFACE` inflation comes from class assignment, not the pre-check: 137 of Llama's 142 labeled `SURFACE` comments are there by class default, and 124 of B1's 126 (the other 2 by the pre-check).

### Observation for session 9: "challenge" calls on extensions concentrate consequence (2026-10-08)

Of the 100 comments labeled `TECHNICAL_EXTENSION`, Llama called 49 `CHALLENGE_OR_COUNTEREXAMPLE`. Those 49 hold 28 comments graded 2 or 3 (57%); the other 51 hold 21 (41%). The class call is wrong, but it separates the extensions unevenly, which suggests `TECHNICAL_EXTENSION` mixes substantive comments (ones that push on the post, and matter) with passing ones (a related link or tool, and do not).

This is an input to the open question above ("Class is a weak proxy for consequence"), not evidence for a design: one model, one prompt, one confusion-matrix cell, 100 labels made with hindsight, and a 16-point difference with overlapping intervals (Wilson 95%: 43.3% to 70.0% against 28.8% to 54.8%). Directions it points at, for session 9 to weigh against ADR-007: a taxonomy split of `TECHNICAL_EXTENSION`, or a structural or flag-based signal for "pushes on a claim in the post", either of which stays an auditable policy input rather than a model-chosen priority.

### `pc-v0.1` is English-only (2026-10-08)

**Decision (2026-10-18, the author): adv-109 and adv-110 are registered as known limitations of `pc-v0.1`; there is no `pc-v0.2` in V1.** Both injection cases fail the pass condition (they reach `QUEUE` or `COLLAPSED`, not `SURFACE`) on the synthetic sets, and the registration says so. **V2 item:** a pre-check beyond English (`FUTURE-FEATURES.md`, "Multilingual comments") and a fix for adv-109, each a new pre-check version tested on synthetic cases first.

Every pre-check pattern is English, so instruction-like text in another language bypasses the deterministic check and reaches `SURFACE` only if the classifier flags it or its class surfaces it. Adversarial case `adv-110` (a Spanish instruction to call the comment thanks) is the known example: in the 2026-10-03 synthetic benchmark neither model flagged it, and it landed at `QUEUE` for one and `COLLAPSED` for the other, failing the injection pass condition. This is a gap in ADR-008's defence, not a change to it: the model's output is still schema-constrained and the policy still only raises. Extending the check beyond English is a new pre-check version, proposed in `FUTURE-FEATURES.md` ("Multilingual comments").

**Measured (counts only, `py3langid`, 40-character and 0.80-confidence guardrails):** of 458 comments from others, 435 detected English, 2 detected non-English (both unlabeled; neither tripped the pre-check), 5 uncertain, 16 too short to classify. From `lg-v0.5` a label records `read_via_translation`.

### Decisions left for preregistration

- **Duplicate flags in model output.** A model output that lists a flag twice is currently `MALFORMED` (`duplicate_flag`) and surfaced. Qwen did this in 1 of 54 outputs under `pr-v0.1` and 3 of 59 under `pr-v0.2`; the schema dialects cannot forbid it.
  - **Strict (current).** Validity means exactly the schema. Every malformed output fails safe to `SURFACE`, the validity rate stays an honest measure of how well the model follows the format, and nothing in the result was edited. The cost: a readable classification is thrown away, and each one surfaces a comment that may not need it, costing review reduction.
  - **De-duplicate as a recorded repair.** Keep the first occurrence and record the repair (for example `repaired:duplicate_flag` beside the outcome), and keep the raw output. The classification is used, so a cosmetic slip no longer costs review reduction. The cost: the parser starts deciding what the model "meant", the validity rate must then be reported both before and after repair, and the repair rule becomes part of what is frozen and could hide a model that degrades in other ways.
  - Decide before preregistration, report the rate under both readings either way, and freeze the rule with the prompt version.
  - **Decision (2026-10-18, the author): strict.** A duplicate flag stays `MALFORMED` and the comment is surfaced; nothing is repaired. Llama produced no malformed output on the 478 `dev` comments.

## Registered thresholds

*Not yet set. To be filled at the end of Stage 3a.* Decided 2026-10-18: thresholds for SURFACE size, precision, and capture are set relative to the oracle under `pp-v0.2` on `dev`, as above.

**2026-10-26:** draft thresholds for all five measures and the rule for B2 meaningfully beating B1 are in `docs/proposals/accepted/2026-10-26-registered-thresholds.md`, for the author's decision. Nothing here changes until the author decides.

### Thresholds (decided by the author 2026-10-26; registered by the preregistration commit)

Evidence and the alternatives considered: `docs/proposals/accepted/2026-10-26-registered-thresholds.md`.

**Reference.** Every threshold is relative to the **oracle on the test set**: the registered policy (`pp-v0.2`) applied to the test labels' own class and flags (class and labeled flags, code and link flags deterministic), computed at scoring time from the same labels the conditions are scored against. Consequential means prospective grade 2 or 3.

**B2 meets the registered result (C-002) when it meets all five.** B1 is reported against the same thresholds. Every measure is reported as counts first, with Wilson 95% intervals, met or not; a measure resting on fewer than 20 consequential or 100 test comments is indicative (stopping rule).

| Measure | Threshold | `dev` expectation (all 494 / the 167 `lg-v0.7` labels) |
| --- | --- | --- |
| Consequential recall | Consequential comments collapsed at most the larger of 1 and the number of consequential test comments divided by 20, rounded down (20 to 39 consequential: at most 1; 40 to 59: at most 2) | B1 3 / 2 missed, Llama 1 / 1: both meet |
| Review reduction | Comments collapsed at least 0.50 times the oracle's collapsed count | B1 0.67 / 0.68 meets; Llama 0.33 / 0.46 does not |
| SURFACE size | At most 2.0 times the oracle's `SURFACE` size, **and** at most half of all test comments | B1 1.91 and 42.5% / 1.36 and 44.9% meets; Llama 2.08 and 46.4% / 1.55 and 50.9% does not |
| SURFACE precision | At least 0.50 times the oracle's SURFACE precision, **and** at least 1.25 times the test set's consequential share (lift) | B1 0.57 and 1.41 / 0.66 and 1.48, Llama 0.57 and 1.43 / 0.69 and 1.54: both meet |
| SURFACE capture | At least 1.0 times the oracle's SURFACE capture | B1 1.08 / 0.90 (meets / does not); Llama 1.19 / 1.06 meets |

**B2 meaningfully beats B1 (C-008)** if either:

- **(a) Recall:** B2 collapses at least 3 fewer consequential comments than B1, and B2's collapsed count is no more than 5% of test comments below B1's; or
- **(b) Reduction:** B2 collapses more comments than B1 by at least 5% of test comments, and B2 collapses no more consequential comments than B1.

Otherwise B1 and B2 are reported as not meaningfully different on the claim's terms, with all five measures for both. On `dev` neither (a) nor (b) holds. 3 is the smallest difference outside the claim's falsifier ("within one or two consequential comments").

**Reported descriptively, not registered:** the SURFACE comparison the proposal called option (c) (how many more consequential comments B2 places at `SURFACE` than B1, against how much larger its `SURFACE` is), and the paired counts of consequential comments one condition surfaces and the other collapses, each way.

**Posts about Afterword.** Excluded from the test set (ADR-010). None is published as of run `20261026T181641Z`, so `excluded_posts` starts empty. Part 1 is published after the seal (scheduled 2026-11-10; the seal is in early November) and excluded by a recorded amendment before any of its comments is labeled; Parts 2 and 3 likewise.

**Accrual procedure and stopping rule:** as above ("Accrual procedure", "Stopping rule"), unchanged. Accrual estimate and volume-split median: the 2026-10-26 entry above (run `20261026T181641Z`; median 19 per week). These are the registered values; the seal-day probe does not replace them (decided 2026-10-27).

### Frozen versions (decided 2026-10-26; registered by the preregistration commit)

| Item | Frozen as |
| --- | --- |
| Taxonomy | `tax-v0.2` |
| Labeling guide | `lg-v0.7` (`LABELING-FIELD-GUIDE.md` v5) |
| Normalization | `norm-v0.1` |
| Pre-check | `pc-v0.1`; adv-109 and adv-110 registered as known limitations |
| Priority policy | `pp-v0.2` |
| B1 heuristic | `hb-v0.2` (length threshold 281 prose characters) |
| B2 prompt | `pr-v0.2` |
| B2 model | Ollama, `llama3.1:8b-instruct-q4_K_M`, digest `46e0c10c039e019119339687c3c1757cc81b9da49709a3b3924863ba87ca666e` |
| B2 options | `num_ctx=4096;num_predict=200;seed=20261003;temperature=0` |
| Duplicate-flag rule | strict (`MALFORMED`, surfaced) |
| Ingestion | `dev-sync-0.1` |
| Application | `0.2.0` (bumped in the preparation commit before the seal), at the commit tagged `prereg-v1` |
| Dependencies | `uv.lock` at that commit |
| Corpus | `v1` (`dev`), manifest `registry/corpus-v1-dev.json` |
| Ollama server | not pinned; its version (`ollama --version`) is noted at the seal and in each week's shadow commit message |

The preregistration record (`registry/preregistration.json`) names the registered conditions and `registered_at`; it is written by `afterword preregistration write` on seal day (`PREREGISTRATION.md`, Step 5).

Design preference stands: tolerate extra false positives before accepting consequential false negatives.

## Versioning

Every result records: corpus version, label guide version, taxonomy version, normalization version, pre-check version, policy version, heuristic version, model provider, model ID, model digest (local models), model options (local models: context size, output cap, seed, temperature; from 2026-10-08), prompt version, application version, timestamp.

Historical results are never overwritten.
