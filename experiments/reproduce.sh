#!/bin/sh
# Run in a clean Python 3.12 virtual environment with the README dependencies.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d)
echo "Writing downloaded sources and measurements to $work"
cd "$work"
curl -fsSL 'https://raw.githubusercontent.com/MISP/misp-book/1764dfc99cd5f7fb1c9e65badf1b210061a645d7/disinformation/examples/lydora-analyst-data.json' -o case.json

fetch_source() {
    git init -q "$1"
    git -C "$1" fetch -q --depth=1 "https://github.com/MISP/$1.git" "$2"
    git -C "$1" checkout -q --detach "$2"
}

fetch_source PyMISP 5ec0d3bf6e63ac433b159b38f0a2fddf55a85727
fetch_source misp-stix 5938591d4fc53a0da3bab019ba36b370d92888fa

measure() {
    PYTHONPATH="$2" python "$here/check.py" case.json > "$1.json"
    diff -u "$here/results/$1.json" "$1.json"
    echo "$1 matched"
}

measure baseline ''
measure client "$work/PyMISP"
measure converter "$work/misp-stix"
measure both "$work/PyMISP:$work/misp-stix"
