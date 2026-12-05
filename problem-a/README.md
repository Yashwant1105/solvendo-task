# Problem A: The Reconciler

Find the rows in `register_a.csv` and `register_b.csv` that refer to the same company.

**Limits:** under 90 seconds, one CPU core, no internet, clean Linux machine, unseen data.

**Metric:** F1 on matched pairs.

## Deliverables

- [x] `run.sh`, called as `./run.sh register_a.csv register_b.csv matches.csv`
- [x] Code
- [ ] `SETUP.md`, if anything needs installing
- [ ] `matches.csv`: two columns, no header
- [ ] `claims.json`: expected precision, recall, F1 and how they were measured
- [ ] Format checker passes

## Running

```
./run.sh register_a.csv register_b.csv matches.csv
```

Python 3 standard library only. Set `PYTHON` to use an interpreter other than
`python3`. About 12 seconds on a Windows laptop; not yet timed on Linux.

## How it works

1. `reconciler/clean.py`: normalise names, suffixes, cities, addresses and dates.
2. `reconciler/candidates.py`: shortlist B records per A record (same name,
   same name without spaces, closest names sharing the first word, same street,
   same incorporation date). Conflicting jurisdictions are never paired.
3. `reconciler/features.py`: 19 comparison features per pair.
4. `model/scorer.json`: logistic regression weights and threshold, fitted by
   `tools/train.py` on the 2,000 development rows.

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
