#!/bin/sh
# Run from the package folder:  sh verify-it-yourself/run_checks.sh   (python3 standard library only, under 1 s)
set -u
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
python3 "$D/check_ratio.py" "$D/../object/instance.json"
