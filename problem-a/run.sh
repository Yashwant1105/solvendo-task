#!/bin/sh
# Usage: ./run.sh register_a.csv register_b.csv matches.csv
# Needs Python 3.6 or newer; standard library only. Set PYTHON to override.
set -eu
if [ "$#" -ne 3 ]; then
    echo "usage: $0 register_a.csv register_b.csv matches.csv" >&2
    exit 2
fi
HERE=$(cd "$(dirname "$0")" && pwd)
PYTHONPATH="$HERE${PYTHONPATH:+:$PYTHONPATH}" exec "${PYTHON:-python3}" -B -m reconciler "$1" "$2" "$3"
