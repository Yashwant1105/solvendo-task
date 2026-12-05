# Problem A: The Reconciler

Find the rows in `register_a.csv` and `register_b.csv` that refer to the same company.

**Limits:** under 90 seconds, one CPU core, no internet, clean Linux machine, unseen data.

**Metric:** F1 on matched pairs.

## Deliverables

- [ ] `run.sh`, called as `./run.sh register_a.csv register_b.csv matches.csv`
- [ ] Code
- [ ] `SETUP.md`, if anything needs installing
- [ ] `matches.csv`: two columns, no header
- [ ] `claims.json`: expected precision, recall, F1 and how they were measured
- [ ] Format checker passes

## Tests

Run from this folder (standard library only):

```
python -m unittest discover -s tests -t .
```

## Holdout

500 of the 2,500 sample-key rows are held out (`tools/holdout_ids.txt`, seed in
`tools/split.py`). Tuning reads labels only through `tools.split.load_key`, which
excludes them. They are scored once, at the end.

Caveat: before the split was made, the whole sample key was used for initial data
exploration and to spot three suffix spellings (`P Ltd`, `Pet. Ltd.`, glued
`Pte Ltd`). The holdout is therefore not completely unseen.
