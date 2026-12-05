# Problem B: The Verifier

Judge thirty statements as `supported`, `contradicted` or `unverifiable`, with a
confidence from 0.34 to 1.0. Only the establishing document counts as support.

**Metric:** Brier score (lower is better).

## Deliverables

- [ ] `answers.json`: verdict, confidence, primary source and reasoning per claim
- [ ] `claims_check.json`: expected number correct, expected Brier score and how they were measured
- [ ] Format checker passes
