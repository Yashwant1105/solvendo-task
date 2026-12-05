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

One test is skipped unless the provided dataset is present in `../data/problem-a/`.

## Linux test results

Tested on 5 December 2026 in Docker on a Windows laptop, using only the files
committed to this repository, with networking disabled (`--network none`) and
CPU time limited to one core (`--cpus 1`). The program is single-threaded.

| Image | Unit tests | Run time (two runs) | Format checker |
|---|---|---|---|
| `python:3.8-slim` (3.8.20) | pass | 22.5 s, 24.7 s | pass, 31,542 pairs |
| `python:3.12-slim` (3.12.16) | pass | 19.4 s, 16.5 s | pass, 31,542 pairs |

Output was byte-identical on both versions and on Windows (Python 3.10).
Python versions older than 3.8 have not been tested.
