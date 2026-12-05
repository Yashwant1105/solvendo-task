# Setup

## Requirements

- Linux with `sh`
- Python 3.8 or newer, available as `python3`
- Nothing to install: the program uses only the Python standard library, and
  the trained weights are included in `model/scorer.json`
- No internet access needed

## Run

From any folder:

```
./run.sh register_a.csv register_b.csv matches.csv
```

If `./run.sh` reports "permission denied" (archives can lose the executable
flag), either of these works:

```
sh run.sh register_a.csv register_b.csv matches.csv
chmod +x run.sh
```

To use a different interpreter, set `PYTHON`:

```
PYTHON=/usr/bin/python3.11 ./run.sh register_a.csv register_b.csv matches.csv
```

A progress line with the match count and run time goes to stderr. Only the
output file is written.

## Tests (optional)

```
cd problem-a
python3 -m unittest discover -s tests -t .
```

Three tests are skipped unless the provided dataset is present in `../data/problem-a/`. Two of them are regression tests that run the full pipeline once, which takes about 20 seconds:

- `test_regression_score`: precision, recall and F1 on the 2,000 development rows must stay within 0.01 of the recorded values. These rows are the training data, so this is a guard against regressions, not a quality estimate. The holdout rows are never read.
- `test_regression_output`: the output must match the committed `matches.csv` byte for byte. After an intended change, regenerate `matches.csv` with `run.sh` and commit it.

## Linux test results

Tested on 5 December 2026 in Docker on a Windows laptop, using only the files
committed to this repository, with networking disabled (`--network none`) and
CPU time limited to one core (`--cpus 1`). The program is single-threaded.

| Image | Unit tests | Run time (two runs) | Format checker |
|---|---|---|---|
| `python:3.8-slim` (3.8.20) | pass (67) | 15.5 s, 15.6 s | pass, 31,577 pairs |
| `python:3.12-slim` (3.12.16) | pass (67) | 14.3 s, 13.9 s | pass, 31,577 pairs |

Output was byte-identical on both versions and on Windows (Python 3.10).
Python versions older than 3.8 have not been tested.
