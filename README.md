# Solvendo Internship Task

My work on the two problems in the Solvendo problem statement, plus the AI prompt
history.

| Folder | Problem | Result |
|---|---|---|
| [problem-a](problem-a/) | The Reconciler: match companies across two registers | Holdout precision 0.991, recall 0.967, F1 0.979; claimed 0.98 / 0.96 / 0.97 |
| [problem-b](problem-b/) | The Verifier: judge thirty statements against official documents | 30 answers; expected 27 correct, expected Brier score 0.16 |
| [prompt-history](prompt-history/) | How the work was done with AI | My prompt notes and the full conversation |

The provided datasets and format checkers are not in this repository. To run
the tests and checkers locally, place them like this:

```
data/problem-a/   register_a.csv  register_b.csv  sample_key.csv  check_format.py
data/problem-b/   claims.json     check_format.py
```

---

## Problem A: The Reconciler

Find the rows in `register_a.csv` and `register_b.csv` that refer to the same
company. Limits: under 90 seconds, one CPU core, no internet, a clean Linux
machine and unseen data. Scored by F1 on matched pairs.

### Deliverables (in `problem-a/`)

| File | Contents |
|---|---|
| `run.sh` | `./run.sh register_a.csv register_b.csv matches.csv` |
| `reconciler/`, `model/scorer.json` | The program and its trained weights |
| `SETUP.md` | Requirements (Python 3.8+, standard library only, nothing to install, no internet), run instructions and Linux test results |
| `matches.csv` | 31,542 pairs, two columns, no header |
| `claims.json` | Expected precision 0.98, recall 0.96, F1 0.97, and how they were measured |

The official format checker passes. On Linux, offline and limited to one CPU,
a run takes about 16 seconds with Python 3.8 or 3.12, and the output is
byte-identical to the committed `matches.csv`.

### How it works

1. `reconciler/clean.py` normalises names, legal suffixes, cities, addresses and dates.
2. `reconciler/candidates.py` shortlists B records for each A record: same name,
   same name without spaces, the closest names sharing a first word, same street,
   or same incorporation date. Records in conflicting jurisdictions are never paired.
3. `reconciler/features.py` computes 19 comparison features per pair. Name
   similarity uses character-trigram Jaccard.
4. `model/scorer.json` holds logistic regression weights and a threshold, fitted by
   `tools/train.py` on the 2,000 development rows of the sample key.

### Evaluation

- 500 of the 2,500 sample-key rows are held out (`tools/holdout_ids.txt`, seed
  in `tools/split.py`). All tuning reads labels through `tools.split.load_key`,
  which leaves them out.
- Grouped 5-fold cross-validation on the development rows gave F1 0.969.
- The holdout was scored once, after the model was final: precision 0.991,
  recall 0.967, F1 0.979 (`tools/holdout_result.json`). Nothing changed afterwards.
- The claims are the holdout figures minus 0.01.
- Caveat: before the split, the whole sample key was used for initial data
  exploration and to spot three suffix spellings (`P Ltd`, `Pet. Ltd.`, glued
  `Pte Ltd`), so the holdout is not completely unseen.

### Tests

```
cd problem-a
python3 -m unittest discover -s tests -t .
```

63 tests. Three of them need the dataset in `data/problem-a/` and are skipped
without it:
- `test_regression_score` checks that precision, recall and F1 on the
  development rows stay within 0.01 of the recorded values.
- `test_regression_output` checks that the output still matches the committed
  `matches.csv` byte for byte.

---

## Problem B: The Verifier

Judge thirty statements as `supported`, `contradicted` or `unverifiable` as of
4 December 2026, with a confidence from 0.34 to 1.0. Only the document that
establishes a fact counts as support. Scored by Brier score (lower is better).

### Deliverables (in `problem-b/`)

| File | Contents |
|---|---|
| `answers.json` | Verdict, confidence, primary source and one-line reasoning for each claim |
| `claims_check.json` | Expected 27 correct and expected Brier score 0.16, and how they were worked out |
| `evidence.md` | For each claim: the official document, the text that decides it, whether it was read verbatim, and the confidence tiers |
| `tools/brier.py` | The brief's scoring rule and the expected-score calculation |

| Verdict | Claims |
|---|---|
| Supported (12) | c-01, 03, 06, 08, 11, 13, 15, 20, 22, 24, 25, 30 |
| Contradicted (12) | c-02, 05, 07, 09, 10, 14, 16, 17, 19, 21, 26, 28 |
| Unverifiable (6) | c-04, 12, 18, 23, 27, 29 |

### Checks

```
cd problem-b
python3 -m unittest discover -s tests -t .
python3 -m tools.brier answers.json
python3 /path/to/check_format.py answers.json /path/to/claims.json
```

The last command uses the format checker and `claims.json` supplied with the
problem. With the data laid out as above, they are at
`../data/problem-b/check_format.py` and `../data/problem-b/claims.json`.
The tests check the scoring against every worked number in the brief, and
check that `claims_check.json` agrees with `answers.json`.

---

## Prompt history

All work was done with Claude Code in VS Code on 5 December 2026.

| File | Contents |
|---|---|
| `prompt-history/prompts.md` | My own notes: the main prompts I gave, in order |
| `prompt-history/transcript.md` | The full conversation, unedited apart from redactions |
| `prompt-history/export_transcript.py` | The script that produced the transcript from Claude Code's session logs |

The transcript covers three sessions:

| Session | Time (UTC) | What happened |
|---|---|---|
| 1 | 06:50–07:10 | First reading of the brief, a model switch, and the start of Problem A, until the conversation ran out of context |
| 2 | 07:13–07:14 | A false start that could not continue ("Prompt is too long") |
| 3 | 07:16 onwards | The main session: data profiling, repo setup, Problem A built step by step, holdout evaluation, regression tests, Problem B research and answers, and the final audit |

**What the transcript contains:**
- Every prompt and reply, in full.
- Each tool call as one line, with its output shortened.
- Markers where Claude Code summarised the conversation after reaching its context limit. The summaries themselves are omitted because they repeat earlier messages.

Hidden reasoning, system reminders and API bookkeeping are left out.

**Redactions:**
- Email addresses, except hr@solvendo.io.
- The account folder name in file paths and `ls` listings, shown as `<user>`.
- Names of personal files outside the project that appeared in one directory listing.

The redaction rules are generic: the script works out the account name when it runs.

**To regenerate:**

```
python export_transcript.py transcript.md <session1>.jsonl <session2>.jsonl <session3>.jsonl
```

The `.jsonl` logs are in Claude Code's project folder (`~/.claude/projects/`).
