# Problem A: The Reconciler

Find the rows in `register_a.csv` and `register_b.csv` that refer to the same company.

**Limits:** under 90 seconds, one CPU core, no internet, clean Linux machine, unseen data.

**Metric:** F1 on matched pairs.

## Deliverables

- [x] `run.sh`, called as `./run.sh register_a.csv register_b.csv matches.csv`
- [x] Code
- [x] `SETUP.md`
- [x] `matches.csv`: two columns, no header (31,542 pairs)
- [x] `claims.json`: expected precision 0.98, recall 0.96, F1 0.97
- [x] Format checker passes

## Running

```
./run.sh register_a.csv register_b.csv matches.csv
```

Python 3 standard library only. Set `PYTHON` to use an interpreter other than
`python3`. About 17–25 seconds on Linux with one CPU; see `SETUP.md`.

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
excludes them. They were scored once, after the model was final: precision 0.991, recall 0.967,
F1 0.979 (`tools/holdout_result.json`). Nothing was changed afterwards.

Caveat: before the split was made, the whole sample key was used for initial data
exploration and to spot three suffix spellings (`P Ltd`, `Pet. Ltd.`, glued
`Pte Ltd`). The holdout is therefore not completely unseen.
