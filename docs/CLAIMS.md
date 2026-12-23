# Claims and Experiment Ledger

This file records claims before the application has a chance to make them appear inevitable.

## Update rule

When evidence changes a claim, append the result and date. Do not rewrite the original claim to match the outcome.

---

## C-001: Operational classification is useful

**Claim:** Most comments can be assigned to a small set of operational categories that help an author decide what to inspect next.

**Evidence needed:** Human-labeled corpus shows useful agreement and manageable ambiguity.

**Would weaken/falsify:** Large share of comments require bespoke categories or classification does not affect review behavior.

**Status:** UNTESTED

- 2026-10-02: Measurement linked to labeler self-agreement (`LABELING-GUIDE.md`) and `UNCERTAIN` rate. No evidence yet.
- 2026-10-08: Provisional, from 302 `dev` labels. The categories are usable (1 `UNCERTAIN` in 302), but class is a weak proxy for consequence: 49 of the 84 comments graded 2 or 3 are `TECHNICAL_EXTENSION`, a `QUEUE` class, and 22 of the 46 `TECHNICAL_QUESTION` comments, a `SURFACE` class, are graded 1 (`EVALUATION.md`, "Class is a weak proxy for consequence"). The claim says categories help decide what to inspect next; on this evidence they decide whether to inspect, not well what to inspect first. The claim text is unchanged.
- 2026-10-18: Provisional, from all 478 `dev` labels. 2 `UNCERTAIN` in 478. The weak-proxy reading holds: 65 of the 129 comments graded 2 or 3 are `TECHNICAL_EXTENSION` (a `QUEUE` class), and 25 of the 66 `TECHNICAL_QUESTION` comments (a `SURFACE` class) are graded below 2. The claim text is unchanged.
- 2026-10-23: Weakened, provisionally, from the `dev` self-agreement check (80 of the 112 drawn comments relabeled 16 to 20 days after their originals, in one sitting; the sample oversamples comments graded 2 or 3). Agreement on primary class is 38 of 80, Cohen's kappa 0.344. Of 42 class changes, 18 are `TECHNICAL_EXTENSION` to `CONVERSATIONAL` and 30 start from `TECHNICAL_EXTENSION` (40 originals, 8 kept); `TECHNICAL_QUESTION` kept 18 of 21. The categories stay usable, but the labeler does not place the boundary between extension and conversation consistently over two to three weeks, so for that boundary the evidence needed ("useful agreement and manageable ambiguity") is not met. The 32 drawn comments not yet relabeled are all shuffled-order labels, and `lg-v0.6` labels are nearly unmeasured (3). Diagnosis: `docs/friction-log/session-13.md`. The claim text is unchanged.
- 2026-10-23 (later): The check is complete, 112 of 112 (`EVALUATION.md` v20). Class agreement 55 of 112, kappa 0.358: 0.344 in the first, rushed sitting (80) and 0.398 in the second, unhurried one (32), so class agreement stays low at either pace. Of 57 class changes, 23 are `TECHNICAL_EXTENSION` to `CONVERSATIONAL`; 14 of 55 original extensions stayed extensions. Both classes default to `QUEUE`, so the boundary moves agreement, not tiers. `lg-v0.7` adds an explicit reuse test for that boundary, and the 150 publication-order labels are relabeled under it. The claim text is unchanged.
- 2026-10-26: The calibration pass under `lg-v0.7` is complete (`EVALUATION.md` v21). Against their originals (`lg-v0.2`, about three weeks earlier), the 150 calibration labels agree on class in 75, Cohen's kappa 0.392, close to the self-agreement check's 0.358. `TECHNICAL_EXTENSION` fell from 49 to 16, toward `CONVERSATIONAL` (15) and toward `SURFACE` classes (`CHALLENGE_OR_COUNTEREXAMPLE` 8, `TECHNICAL_QUESTION` 7). Unlike the extension-to-conversational move, the move into `SURFACE` classes changes tiers. Class agreement across guide versions stays low; whether `lg-v0.7` is consistent with itself is not measured. 2 `UNCERTAIN` in 494. The claim text is unchanged.

## C-002: Prioritization can reduce review workload

**Claim:** Suggested priority can reduce immediate-review volume while preserving consequential comments.

**Evidence needed:** Assisted review reduces inspected items/time while maintaining high consequential recall.

**Would weaken/falsify:** Consequential false negatives remain common or review savings are trivial.

**Status:** UNTESTED

- 2026-10-02: Priority is now policy-computed (ADR-007). Measured on `test-natural` for reduction and `test-enriched` for recall. No evidence yet.
- 2026-10-02 (later): ADR-010 amended. `test-natural` and `test-enriched` are replaced by one prospective `test` set (comments on posts published after preregistration), which measures both reduction and recall. No evidence yet.
- 2026-10-08: Provisional, from 302 `dev` labels (not the test set). Under `pp-v0.1` even perfect classification collapses at most 57 of 302 (18.9%) and places 54 of the 84 consequential comments at `QUEUE`, not `SURFACE`, because class is a weak proxy for consequence. The reduction available from class-based priority is therefore modest by construction, and the ordering within the review threshold carries little of the consequence. SURFACE size, precision, and capture are now co-primary measures (`EVALUATION.md` v13). How consequence should reach the tier is the open design question for session 9, in tension with ADR-007. The claim text is unchanged.
- 2026-10-18: Provisional, from all 478 `dev` labels. Under `pp-v0.1` perfect classification collapses at most 111 of 478 with class defaults alone (23.2%; 57 of 302 before) and 94 of 478 with the labeled flags (19.7%; 44 of 302 before); under `pp-v0.2`, 103 (21.5%). None of them is consequential. 75 of the 129 consequential comments still sit at `QUEUE` under perfect classification (SURFACE capture 54 of 129). The reduction available from class-based priority stays modest, and how consequence reaches the tier stays open. The claim text is unchanged.
- 2026-10-18 (later): Decision by the author: the class-based ceiling is **accepted for V1**. `pp-v0.2` is the applied policy, class-default remaps are rejected, and thresholds will be registered relative to the oracle under `pp-v0.2` (reduction 103 of 478, SURFACE capture 54 of 129). How consequence could reach the tier is carried to V2 (`FUTURE-FEATURES.md`). The claim is tested on the test set against that ceiling. The claim text is unchanged.
- 2026-10-26: Provisional, from all 494 `dev` labels after the `lg-v0.7` calibration pass (`EVALUATION.md` v21). Under `pp-v0.2` perfect classification collapses 118 of 494 (23.9%), places 88 of the 158 consequential comments at `SURFACE` and 69 at `QUEUE`, and collapses 1 (a comment labeled `LIGHTWEIGHT_ACKNOWLEDGMENT` and graded 2): for the first time the ceiling's recall is below 100%. The relabel moved the ceiling more than it moved either classifier's scores: on the 150 relabeled comments the oracle's `SURFACE` holds 43 of 58 consequential, against 16 of 39 under the original labels. Draft thresholds against the oracle are in `docs/proposals/accepted/2026-10-26-registered-thresholds.md`. The claim text is unchanged.
- 2026-10-26 (later): Decision by the author: thresholds are relative to the oracle computed on the test set's own labels under `pp-v0.2`. B2 meets the registered result when it meets all five: consequential comments collapsed at most the larger of 1 and one per 20 consequential test comments; collapsed at least 0.50 times the oracle's; `SURFACE` at most 2.0 times the oracle's and at most half of all test comments; SURFACE precision at least 0.50 times the oracle's and at least 1.25 times the test set's consequential share; SURFACE capture at least the oracle's (`EVALUATION.md` v22, "Registered thresholds"). On `dev`, B1 meets all five on all 494 labels and Llama meets recall, precision, and capture but not reduction or size. Registered by the preregistration commit. The claim text is unchanged.
- 2026-12-22: **Held, on the registered terms, on the sealed test set** (`docs/evaluation/2026-12-test-result.md`). 110 test comments, 60 graded 2 or 3, scored once under `pp-v0.2` against the oracle on the test set (collapsed 12, `SURFACE` 29, precision 28 of 29, capture 28 of 60). B2 meets all five: consequential collapsed 0 (bar: at most 3); collapsed 10 (bar: at least 6); `SURFACE` 43 (bar: at most 55); SURFACE precision 30 of 43, 69.8% (bar: at least 68.2%, the lift binding; one comment of margin); SURFACE capture 30 of 60 (bar: at least 28 of 60). B1 also meets all five (2; 16; 47; 39 of 47; 39 of 60). The falsifier is not met: consequential false negatives are rare (0 for B2, 2 for B1). What "held" covers is limited. The review saving is small in absolute terms: B2 collapses 10 of 110 (9.1%), because perfect classification would collapse only 12; the thresholds are relative to that ceiling. Review time was not measured. The claim text is unchanged.

## C-003: Explanations improve oversight

**Claim:** A concise explanation helps the human detect incorrect classification or priority decisions.

**Evidence needed:** Human can identify/reverse errors faster or more reliably with explanations than labels alone.

**Would weaken/falsify:** Explanations merely rationalize outputs or increase review time without improving detection.

**Status:** UNTESTED

- 2026-10-02: Test design added: seeded wrong labels, with and without explanation. No evidence yet.

## C-004: Low-priority collapse is safer than hidden filtering

**Claim:** Collapsing low-priority comments while retaining a `Review all` path provides workload reduction without surrendering visibility.

**Evidence needed:** Users can recover missed comments and understand what was collapsed.

**Would weaken/falsify:** Collapsed groups are effectively never inspected and consequential misses remain undiscovered.

**Status:** UNTESTED

- 2026-10-02: Requires review-event instrumentation, now in V1 scope. No evidence yet.

## C-005: Historical interaction context may improve triage

**Claim:** Prior conversation history with a platform identity can improve interpretation of some comments.

**Evidence needed:** Context-dependent examples where classification/priority materially improves with relevant history.

**Would weaken/falsify:** History adds noise, creates reputation bias, or does not improve consequential recall.

**Status:** DEFERRED UNTIL BASIC CLASSIFIER EXISTS

## C-006: Source-neutral core is justified

**Claim:** A source-adapter architecture can support a second publishing platform without corrupting source-specific semantics.

**Evidence needed:** CoderLegion or another source can be added after V1 with localized adapter changes and explicit capability gaps.

**Would weaken/falsify:** Canonical model repeatedly requires source-specific hacks or normalization destroys meaning.

**Status:** DEFERRED UNTIL SECOND SOURCE

## C-007: Propagation is a meaningful outcome

**Claim:** Recording downstream effects of comments provides more useful information than comment count alone for this author's workflow.

**Evidence needed:** Real comments can be linked to corrections, experiments, code/spec changes, future articles, or retained claims after investigation.

**Would weaken/falsify:** Propagation is too subjective or burdensome to record consistently.

**Status:** UNTESTED

---

Claims below were added on 2026-10-02 during scoping v2.

## C-008: The model adds value beyond heuristics

**Claim:** LLM-assisted classification (B2) achieves materially better consequential recall at the same review reduction, or better reduction at the same recall, than a rule-based heuristic (B1).

**Evidence needed:** B2 outperforms B1 on the sealed test sets, with the difference visible in counts, not only percentages.

**Would weaken/falsify:** B1 matches B2 within one or two consequential comments on the test sets.

**Status:** UNTESTED

- 2026-10-02: Measured on the prospective `test` set (ADR-010 amended), where B1 and B2 run in shadow mode with sealed outputs. No evidence yet.
- 2026-10-08: Provisional, from `dev` (302 labels; tuning set, not the test set). B1 under `pp-v0.1` already matches the oracle ceiling on review reduction (44 of 302 collapsed, as with perfect classes and flags) and surfaces 81 of 84 consequential comments against the oracle's 84. On the claim's two named measures, the room left for B2 to beat B1 on `dev` is therefore at most 3 consequential comments, or reduction beyond the oracle's under `pp-v0.1`, which only a policy change could give. Where B1 is weak is `SURFACE`: 126 comments, 50 of them graded 2 or 3 (39.7%), against the oracle's 55 and 30 of 55. A proposal (`docs/proposals/2026-10-08-surface-co-primary.md`, not yet approved) would make SURFACE size and precision co-primary measures, which would change what "materially better" in this claim is measured on. The claim text is unchanged.
- 2026-10-08 (later): The proposal was accepted by the author with SURFACE capture added, and moved to `docs/proposals/accepted/2026-10-08-surface-co-primary.md`. SURFACE size, precision, and capture are co-primary in `EVALUATION.md` v13. On the 302 labels: B1 capture 50 of 84, oracle 30 of 84. The claim text is unchanged.
- 2026-10-08 (C2): Provisional, from `dev` (302 labels; tuning set, not the test set), with the first full model pass (`llama3.1:8b-instruct-q4_K_M`, `pr-v0.2`, 4096-token context; a candidate, not B2). Against B1 `hb-v0.2` under `pp-v0.1`: recall 84 of 84 against 81 of 84; review reduction 17 of 302 against 45; SURFACE 142 against 126, precision 55 of 142 against 50 of 126, capture 55 of 84 against 50 of 84. Under `pp-v0.2` Llama collapses 25, with the rest unchanged. On the claim's terms the model buys 3 consequential comments at the cost of 20 to 28 fewer collapses, so neither "better recall at the same reduction" nor "better reduction at the same recall" holds on `dev`. Its class agreement with the labels is 84 of 302 (`docs/benchmarks/2026-10-08-dev-set-evaluation.md`). The claim text is unchanged.
- 2026-10-18: Provisional, from all 478 `dev` labels (tuning set, not the test set), with B1 `hb-v0.2` and Llama (`pr-v0.2`, 4096-token context) on all 478. Under `pp-v0.2`: recall 129 of 129 for Llama against 125 of 129 for B1; review reduction 39 against 79; SURFACE 216 against 199, precision 79 of 216 against 77 of 199, capture 79 of 129 against 77 of 129. Class agreement 144 against 131 of 478. The model buys 4 consequential comments at the cost of 40 fewer collapses, so neither "better recall at the same reduction" nor "better reduction at the same recall" holds on `dev`; the recall difference is two comments beyond the falsifier's "one or two". Evidence for the B2 decision is set out without a recommendation in `docs/proposals/accepted/2026-10-18-b2-identity-evidence.md`. The claim text is unchanged.
- 2026-10-18 (later): Decision by the author: **B2 is Llama** (`llama3.1:8b-instruct-q4_K_M`, pinned digest `46e0c10c039e...`, `pr-v0.2`, 4096-token context), **with B1 `hb-v0.2` as the baseline**, under `pp-v0.2`. Accepted with the trade-offs on `dev`: 4 more consequential comments surfaced than B1 (129 against 125 of 129) for about half B1's review reduction (39 against 79 of 478), and a slightly larger, slightly less precise `SURFACE` (216 at 36.6% against 199 at 38.7%). On the tuning set the claim's falsifier ("within one or two consequential comments") is narrowly not met and its reduction clause fails, so C-008 is tested on the test set as registered. Recorded in `EVALUATION.md` v17 ("Which model is B2"). The claim text is unchanged.
- 2026-10-26: Provisional, from all 494 `dev` labels after the `lg-v0.7` calibration pass (tuning set; `EVALUATION.md` v21). Under `pp-v0.2`: recall 157 of 158 for Llama against 155 of 158 for B1; review reduction 39 against 79; `SURFACE` 229 against 210, precision 105 of 229 against 95 of 210, capture 105 of 158 against 95 of 158. The recall difference is now two comments (it was four), inside the falsifier's "one or two", and the reduction clause still fails: on `dev` the falsifier's condition now holds. Their misses do not overlap. A draft rule for "B2 meaningfully beats B1", which would make the falsifier's wording checkable on the test set, is in `docs/proposals/accepted/2026-10-26-registered-thresholds.md`. The claim text is unchanged.
- 2026-10-26 (later): Decision by the author: B2 meaningfully beats B1 on the test set if (a) it collapses at least 3 fewer consequential comments than B1 with a collapsed count no more than 5% of test comments below B1's, or (b) it collapses more comments than B1 by at least 5% of test comments with no more consequential comments collapsed. Otherwise the two are reported as not meaningfully different on the claim's terms. A SURFACE comparison is reported descriptively and is not part of the test (`EVALUATION.md` v22). On `dev` neither (a) nor (b) holds. Registered by the preregistration commit. The claim text is unchanged.
- 2026-12-22: **Falsified, on the registered terms, on the sealed test set** (`docs/evaluation/2026-12-test-result.md`). 110 test comments, 60 graded 2 or 3, scored once under `pp-v0.2`. Consequential collapsed: B1 2, B2 0, a difference of 2, so rule (a) (at least 3) fails. Collapsed in all: B1 16, B2 10, so rule (b) (B2 collapsing more by at least 5.5) fails. B1 and B2 are not meaningfully different on the claim's terms, and the falsifier ("within one or two consequential comments") holds. Paired counts, reported and not tested: of the 60, B2 surfaces 2 that B1 collapses and B1 surfaces none that B2 collapses; at `SURFACE`, 23 under both, 16 under B1 only, 7 under B2 only. Both conditions meet all five registered thresholds (C-002). The claim text is unchanged.

## C-009: The problem exists at this author's volume

**Claim:** The author's DEV comment volume is high enough that chronological review imposes a real attention cost.

**Evidence needed:** Observed comment counts per week and per post, and measured time for a chronological review batch.

**Would weaken/falsify:** Chronological review of a typical week takes only a few minutes. In that case the project continues as a methodology study and is described that way.

**Status:** MEASURED, MIXED. Volume and chronological reading time are measured (2026-10-04 entry). The typical week took under 4 minutes to read, which meets the falsification condition; the busy week took about 17.5 minutes, which does not. The Stage 0 gate decision (continue, or continue as a methodology study) is the author's and is not yet recorded.

- 2026-10-02: Volume measured from probe run `20261002T171152Z` (all 138 published DEV articles; report `baseline-20261002T171152Z`, git-ignored). The run contains no deletion placeholders and none of the hand-test comments.
  - **Totals:** 707 comments returned: 432 from others and 275 by the author (39% of all comments, excluded under ADR-011).
  - **Per article (comments from others):** 74 of 138 articles have none. Median 0, mean 3.1, p90 7, max 62. The top article holds 14.4%, the top 3 hold 34.0%, the top 10 hold 53.9%, and 9 articles cover half of all comments from others.
  - **Per week (comments from others, complete weeks only):** there was almost no volume before March 2026.
    - Trailing 52 weeks: median 0.5, mean 7.4, p90 22, max 60.
    - Trailing 13 weeks: median 7, mean 17.0, p90 44, max 60.
  - **Reading:** the volume is recent and spiky, not steady. Several weeks in the last 13 reached 39 to 60 comments from others, which is enough for chronological review to plausibly cost real attention, but this has not been measured yet.
  - **Weeks chosen for timing:** typical week 2026-09-21 to 2026-09-27 (7 comments from others); busy week 2026-09-07 to 2026-09-13 (44).
  - **Not yet established:** the attention cost itself, which needs a timed chronological review of both weeks. The claim is neither supported nor weakened until then.
- 2026-10-03: The typical week to time is replaced. 2026-09-21 had been re-read twice (once in a practice timing run, which was not recorded as evidence), so a timing of it would no longer be a usable lower bound. The replacement is 2026-07-27 to 2026-08-02 (7 comments from others), the complete week closest to the trailing-13-week median of run `20261002T171152Z`, excluding 2026-09-21 and 2026-09-07. The busy week is unchanged. Only timings confirmed as valid count; practice runs are kept apart. No review time measured yet.
- 2026-10-04: Both chronological timings were recorded as valid on 2026-10-03, from probe run `20261003T141450Z`, and are entered here a day late: every session summary after 2026-10-03 listed them as open. Figures are from the two records under `reports/timing/` (git-ignored), counts and times only.
  - **Typical week, 2026-07-27 to 2026-08-02:** 7 of 7 comments from others read, complete, in 228.4 seconds (3.8 minutes; 32.6 seconds per comment).
  - **Busy week, 2026-09-07 to 2026-09-13:** 44 of 44 read, complete, in 1051.7 seconds (17.5 minutes; 23.9 seconds per comment).
  - **What the figures are.** Both are re-reads of historical weeks, so they are lower bounds on first-read cost (`EVALUATION.md`, Effort measurement). The comments in both weeks had been seen before, when they arrived; how many times each week had been read before its timing is not recorded. No practice timing of either week is on record, and both were timed before any comment in them was labeled (the first labeling batch started at 18:44 UTC that day). They cover reading only, oldest first with each reply chain: not deciding what to do, replying, or following up.
  - **Reading against the falsification condition.** The typical week falls in the "only a few minutes" range named above: under 4 minutes. The busy week does not: about 17.5 minutes for one week's comments. Weekly volume is spiky (trailing 13 weeks: median 7, max 60), so the cost is small in an ordinary week and real in a busy one. On this evidence the claim holds for busy weeks and not for a typical week.
  - **Consequence.** The Stage 0 gate (`ROADMAP.md`) asks for an explicit decision when C-009 shows trivial volume. That decision, to continue as planned or to continue and describe the project as a methodology study, is the author's and is not recorded here.
- 2026-10-04 (later): Stage 0 gate decision by the author: **continue as planned.** This supersedes "not yet recorded" in the status line above, which is left as written. The split this evidence suggests (cheap in a typical week, costly in a busy one) becomes a claim of its own, C-012, tested on the prospective test period.

## C-010: Prospective and retrospective judgment largely agree

**Claim:** For most comments, the author's judgment of consequentiality without hindsight matches judgment with hindsight.

**Evidence needed:** Agreement between prospective and retrospective grades across the labeled corpus.

**Would weaken/falsify:** Many comments become consequential only in hindsight, which would limit what any triage system can achieve and should change how the result is framed.

**Status:** UNTESTED

- 2026-10-07: Provisional, from 302 of 458 `dev` labels (`EVALUATION.md`, 2026-10-07 label summary). Where both grades exist (293), the consequential binary agrees in 262; 4 comments are consequential only in hindsight and 27 only prospectively. By label order: publication order (first 150) 140 of 147 agree, 3 only in hindsight, 4 only prospectively; shuffled order (next 152) 122 of 146 agree, 1 only in hindsight, 23 only prospectively. The direction named in the falsifier (consequential only in hindsight) is rare in both. The shuffled labels show more disagreement in the other direction, whose cause (sample, guide version, or labeler experience) these labels cannot separate. These are historical comments, mostly labeled after replying, so they say little about the prospective test set, where C-010 is measured.
- 2026-10-18: Provisional, from all 478 `dev` labels (labeling complete; `EVALUATION.md` v16). Where both grades exist (465), the consequential binary agrees in 426 (91.6%); 4 comments are consequential only in hindsight and 35 only prospectively. The shuffled labels now span two parts: the first 152 (`lg-v0.3`) agree in 122 of 146 (23 only prospectively), the next 176 (`lg-v0.6`) in 164 of 172 (8 only prospectively, 0 only in hindsight), against 140 of 147 in publication order. The 2026-10-07 entry's contrast between orders is therefore not a property of shuffled labels: the next 176 agree as often as the publication-order labels, and the disagreement sits in the first shuffled 152. The direction named in the falsifier stays rare (4 of 465). Still historical comments, mostly labeled after replying.
- 2026-10-26: Provisional, from all 494 `dev` labels after the `lg-v0.7` calibration pass (`EVALUATION.md` v21). Where both grades exist (481), the consequential split agrees in 432 (89.8%); 1 comment is consequential only in hindsight and 48 only prospectively. The 150 calibration labels hold 0 and 16 of these (the originals: 3 and 4), the shuffled labels 1 and 32. The falsifier's direction is rarer than ever (1 of 481); the other direction, consequential at first glance but not in hindsight, grew with the relabel. Still historical comments, mostly labeled after replying (298 of 494). The claim text is unchanged.
- 2026-12-22: From the 110 test labels (`lg-v0.7`, labeled at first read, 6 after replying; `docs/evaluation/2026-12-test-result.md`). Where both grades exist (106; 4 retrospective grades unknown), the consequential split agrees in 96 (90.6%); 0 comments are consequential only in hindsight and 10 only prospectively. The falsifier's direction does not occur. The retrospective grades were recorded at labeling time, so on these labels they carry little hindsight, and this entry does not weigh them further. The claim text is unchanged.

---

Claims below were added on 2026-10-03 (session 5).

## C-011: The author's judgment drifts over months

**Claim:** The author's judgment of what is consequential drifts measurably over months, beyond short-term inconsistency.

**Evidence needed:** Re-labeling a random `dev` sample at least 3 months after the original labels (naturally, at the end of the prospective test period), compared against the 14-day self-agreement baseline (`LABELING-GUIDE.md`).

**Would weaken/falsify:** Long-term agreement matches 14-day agreement.

**Status:** UNTESTED

- 2026-10-23: The 14-day baseline exists, from `dev` (80 of 112 drawn; originals 2026-10-03 to 2026-10-09, relabeled 2026-10-23 in one sitting). Consequential binary 53 of 80 (66.3%, Wilson 55.4% to 75.7%); 26 comments left consequential (2->1 21, 3->1 3, 2->0 1, 3->0 1) and 1 entered (1->2); 40 of 66 originally graded 2 or 3 were kept. Class kappa 0.344. The change runs in one direction: over 16 to 20 days either the labeler's threshold moved or the two reads differ in care (the relabel was faster, median 25 s against 42 s, and within each original cohort its later half downgraded more: 4 of 19 then 10 of 20, and 4 of 12 then 7 of 13). This is not evidence for or against C-011, which compares months with this baseline. But a baseline this low leaves less room for long-term agreement to fall below it, so the falsifier is easier to meet by default. If `dev` is relabeled, the baseline should be measured again on the new labels before it anchors C-011. Diagnosis: `docs/friction-log/session-13.md`.
- 2026-10-23 (later): The check is complete, 112 of 112 (`EVALUATION.md` v20): consequential binary 80 of 112 (71.4%, Wilson 62.5% to 79.0%), 31 left consequential and 1 entered. The first sitting (80, two batches back to back, median 25 s per comment and falling to 17 s) agreed on 53; the second (32, after a break, median 45 s) on 27 (84.4%, Wilson 68.2% to 93.1%). On the same original group (`lg-v0.3`), 16 of 27 against 19 of 23. This is consistent with part of the 14-day inconsistency being pace rather than judgment, though sitting and post order are not fully separable. Decided: no second 14-day cycle before preregistration; the C-011 relabel at the end of accrual is the long-term check. That relabel should be done at the unhurried pace, or its comparison with this baseline will measure pace as much as drift.

---

Claims below were added on 2026-10-04 (session 7).

## C-012: The value of assisted triage is concentrated in high-volume weeks

**Claim:** Assisted triage delivers most of its value in high-volume weeks; in typical weeks chronological review is already cheap.

**Evidence needed:** Test-period results reported separately for weeks above and below the trailing-13-week median volume.

**Would weaken/falsify:** Benefit is similar across volume levels, or negligible in busy weeks too.

**Status:** UNTESTED

- 2026-10-04: Added after the C-009 timings (typical week 3.8 minutes, busy week 17.5 minutes, both re-reads) and the author's decision to continue as planned. Measured as a secondary analysis in `EVALUATION.md` (volume split). No evidence yet.
- 2026-12-22: Indicative only, from the sealed test set, computed after the reveal (`docs/evaluation/2026-12-test-result.md`, "Volume split"; `scripts/shadow_volume_split.py`, which reproduced the registered score's counts first). The registered median is 19 comments from others per week, and the 7.13-week test period gives 2 weeks above it (20 and 43; 59 test comments, 28 graded 2 or 3) and 6 at or below it (51, 32). Collapsed above against at or below: B1 12 of 59 against 4 of 51, B2 9 of 59 against 1 of 51, the oracle 7 of 59 against 5 of 51. Consequential surfaced: B1 27 of 28 and 31 of 32, B2 28 of 28 and 32 of 32. Both conditions set aside a larger share in the busy weeks at the same recall, which is the direction the claim predicts. The claim is neither held nor falsified, though: the busy group is two weeks, one of them a single comment over the median; the intervals overlap; and review time was not measured. The claim text is unchanged.

---

Claims below were added on 2026-10-07 (session 8), as proposed in `FUTURE-FEATURES.md` (v2). Each belongs to a feature gated on the Stage 3 result; none is tested in V1.

## C-013: Assisted suggestions make propagation recording sustainable

**Claim:** Assisted suggestions make propagation recording sustainable.

**Evidence needed:** Over a defined period, the share of consequential comments with a recorded propagation outcome, with and without suggestions, and the share of suggestions the author accepts.

**Would weaken/falsify:** Recording rates stay low with suggestions, or most suggestions are rejected.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 2 (propagation ledger). No evidence yet.

## C-014: Rediscovery surfaces material the author judges worth revisiting

**Claim:** Rediscovery surfaces material the author judges worth revisiting.

**Evidence needed:** For rediscovery digests over a defined period, the share of surfaced items the author marks as worth revisiting, and how many lead to a recorded action (reply, propagation, new work).

**Would weaken/falsify:** Most surfaced items are judged not worth revisiting, or none leads to action.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 3 (rediscovery). No evidence yet.

## C-015: Reply context improves the author's replies

**Claim:** Reply context improves the author's replies.

**Evidence needed:** Over a defined period, how often the author opens the panel, how often a shown item is marked relevant, and how often the author reports that it changed or informed the reply.

**Would weaken/falsify:** The panel is rarely opened, or shown items are mostly judged irrelevant.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 4 (reply context and position history). No evidence yet.

## C-016: Position summaries are faithful to their sources

**Claim:** Position summaries are faithful to their sources.

**Evidence needed:** An audit of generated position summaries, checking every statement against its cited excerpt.

**Would weaken/falsify:** Summaries contain statements not supported by their citations, or the author frequently judges them to misrepresent their views.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 4 (reply context and position history). No evidence yet.

## C-017: Duplicate-question clustering reduces repeated answering at high volume

**Claim:** Duplicate-question clustering reduces repeated answering at high volume.

**Evidence needed:** On a high-volume account, the share of questions that fall into clusters of two or more, the author's judgment of cluster correctness on a random sample, and the reduction in separate answers written.

**Would weaken/falsify:** Few questions cluster, or sampled clusters are frequently judged wrong.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 5 (duplicate-question clustering). No evidence yet.

## C-018: An unanswered-questions queue reduces questions left unanswered

**Claim:** An unanswered-questions queue reduces questions left unanswered.

**Evidence needed:** Over a defined period, the share of questions from others that receive a reply or a handled mark, compared with a prior period without the queue.

**Would weaken/falsify:** The unanswered share does not change, or the queue is rarely opened.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 6 (unanswered-questions queue). No evidence yet.

## C-019: Feedback extraction captures product signal that would otherwise be lost

**Claim:** Feedback extraction captures product signal that would otherwise be lost.

**Evidence needed:** On a team account, the number of comments exported per period, the share of exports the team keeps (not closed as invalid), and the team's estimate of how many would have been captured by hand.

**Would weaken/falsify:** Few comments qualify, most exports are closed as invalid, or the team already captures the same signal by hand.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-07: Added from `FUTURE-FEATURES.md`, feature 7 (feedback extraction through output adapters). No evidence yet.


## C-020: Local translation lets the author triage and answer non-English comments without misreading them

**Claim:** Local translation, shown beside the original comment and marked as machine-generated, lets the author triage and answer non-English comments without misreading them.

**Evidence needed:** On non-English comments, the author's grade made through the translation against a later grade made with a fluent reader's help or a second translation (agreement on the consequential binary), the share of translations the author judges misleading, and whether any consequential non-English comment was missed.

**Would weaken/falsify:** Grades made through translation often disagree with the checked grades, translations the author judges misleading are common, or non-English comments are too rare for the feature to matter.

**Status:** DEFERRED UNTIL STAGE 3 GATE

- 2026-10-08: Added from `FUTURE-FEATURES.md`, "Multilingual comments". First count on `dev`: 2 of 458 comments from others detected as non-English, 5 uncertain, 16 too short to classify (`docs/benchmarks/2026-10-08-dev-set-evaluation.md`, section 5). No evidence on the claim itself yet.
