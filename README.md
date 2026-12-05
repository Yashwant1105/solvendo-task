# Solvendo Internship 2026

Work on the two problems in the Solvendo problem statement.

| Folder | Problem | Status |
|---|---|---|
| [problem-a](problem-a/) | The Reconciler: match companies across two registers | Done: holdout F1 0.979, claims written |
| [problem-b](problem-b/) | The Verifier: check thirty statements against official documents | Done: 30 answers, expected 27 correct, expected Brier score 0.16 |
| [prompt-history](prompt-history/) | Notes on the AI prompts used during the work | Added: [prompts.md](prompt-history/prompts.md) and the full [transcript.md](prompt-history/transcript.md) |

## Data

The provided datasets and format checkers are not included in this repository.
To work locally, place them as follows:

```
data/problem-a/   register_a.csv  register_b.csv  sample_key.csv  check_format.py
data/problem-b/   claims.json     check_format.py
```
