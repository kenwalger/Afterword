# Afterword: Comment Routine (Test Period)

How to handle new comments during the test period, either for the weekly routine or for a mid-week check when you want to reply. `docs/PREREGISTRATION.md` is the authority. If anything here differs from it, follow the repository document and fix this one.

Run everything in your own PowerShell window, from the repository folder.

## The steps

Mid-week is the first six steps. Shadow mode and its commit happen once a week only.

| Step | Weekly | Mid-Week | Purpose |
| ---- | ------ | -------- | ------- |
| 1 | `uv run --env-file .env afterword probe` | Same | Fetch new comments. Note the **new** run ID it prints. |
| 2 | `uv run afterword ingest --run <new run id>` | Same | Store them. Always use the run ID from step 1, never an old one. |
| 3 | `uv run afterword preregistration posts` | Same | Check for new posts *about Afterword*. |
| 3a | If one appears: `uv run afterword preregistration exclude-post --post <id>`, then commit (below) | Same | Exclude Afterword posts **before** labeling any of their comments. |
| 4 | `uv run afterword label status --run <new run id>` | Same | See how many test comments are waiting. |
| 5 | `uv run afterword label-ui --run <new run id> --set test` | Same | Label blind. The UI must never show what B1 or B2 said; if it does, stop and report it. |
| 6 | Reply on DEV | Reply on DEV | Only after the comment is labeled. |
| 7 | `uv run afterword models verify` | Skip | Confirm the pinned model before shadow mode. |
| 8 | `ollama --version` | Skip | Get the runtime version for the commit message. |
| 9 | `uv run afterword shadow run` | **Skip** | Classify hidden and hash. **Once a week only.** A second run in the same week looks like a do-over. |
| 10 | Commit the shadow ledger (below) | Skip | Seal the week's hash publicly. |
| 11 | `uv run afterword shadow status` | Optional | Check whether the stopping targets are met. It's read-only, so it's safe any time. |

## Commits

**Excluding a post (step 3a):**

```powershell
git add -A
git status
git commit -m "Exclude <post title> from the test set"
git push
```

**Sealing the week (step 10).** Add only the ledger file, and check `git status` before committing:

```powershell
git add registry/shadow-ledger.jsonl
git status
git commit -m "Shadow week N. Ollama vX.Y.Z"
git push
```

Replace `N` with the week number and `vX.Y.Z` with the output of step 8.

## Never, in either routine

| Command | Why |
| --- | --- |
| `classify` | Shows you what B1 or B2 said, which breaks blind labeling. Test comments are classified only by `shadow run`. |
| `evaluate` | Shows results during the test period. |
| `label-ui ... --posts random --seed ...` | The development labeling command, not the test one. Test labeling is always `--set test`. |
| `preregistration write` | A seal step; it runs once only. |
| `corpus export` | A seal step; it runs once only. |
| `shadow run` twice in one week | Looks exactly like rerunning a classification for a better answer. |

## Safe any time

`probe`, `ingest`, `preregistration posts`, `label status`, `shadow status`, `corpus verify`, and `models verify`. These either only add new data or only read.

## If something goes wrong

| Situation | What to do |
| --- | --- |
| Labeling shows no new comments | You probably used an old run ID. Run `probe` again and use the ID it prints. |
| You replied before labeling | Label it anyway, and don't relabel to hide it. The system records `replied_before_labeling`, which is allowed; just keep it rare. |
| You're not sure an exclusion ran | Run `preregistration posts`. It's read-only. |
| You missed a week | No harm. The next probe picks up everything since the last one. Run `shadow run` once for the week you're in. |
| Any command errors or prints something unexpected | Stop. Don't improvise a fix. Bring the output, which is counts and IDs only, to a Claude Code session. |

## Ground rules

- Never paste comment text anywhere. Console output is counts, IDs, and hashes only, and is safe to share.
- Label before replying wherever you can.
- The taxonomy, policy, prompt, heuristic, model, and thresholds stay frozen until the reveal.