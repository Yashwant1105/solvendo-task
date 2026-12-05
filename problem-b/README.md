# Problem B: The Verifier

Judge thirty statements as `supported`, `contradicted` or `unverifiable`, with a
confidence from 0.34 to 1.0. Only the establishing document counts as support.

**Metric:** Brier score (lower is better).

## Deliverables

- [x] `answers.json`: verdict, confidence, primary source and reasoning per claim
- [x] `claims_check.json`: expected 27 correct, expected Brier score 0.16
- [x] Format checker passes

## Files

| File | Contents |
|---|---|
| `evidence.md` | For each claim, the official document, the text that decides it, whether it was read verbatim, and the confidence tiers |
| `answers.json` | The 30 answers |
| `claims_check.json` | The expected score and how it was worked out |
| `tools/brier.py` | The brief's scoring rule and the expected-score calculation (`python -m tools.brier answers.json`) |
| `tests/` | Checks the scoring against every worked number in the brief, and checks that `answers.json` and `claims_check.json` agree |

## Result

| Verdict | Claims |
|---|---|
| Supported (12) | c-01, 03, 06, 08, 11, 13, 15, 20, 22, 24, 25, 30 |
| Contradicted (12) | c-02, 05, 07, 09, 10, 14, 16, 17, 19, 21, 26, 28 |
| Unverifiable (6) | c-04, 12, 18, 23, 27, 29 |

## Checks

```
cd problem-b
python -m unittest discover -s tests -t .
python ../data/problem-b/check_format.py answers.json ../data/problem-b/claims.json
```
