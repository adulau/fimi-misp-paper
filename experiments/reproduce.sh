#!/bin/sh
# Run in a clean Python 3.12 virtual environment with the README dependencies.
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
work=$(mktemp -d)
echo "Writing downloaded sources and measurements to $work"
cd "$work"
curl -fsSL 'https://raw.githubusercontent.com/MISP/misp-book/1764dfc99cd5f7fb1c9e65badf1b210061a645d7/disinformation/examples/lydora-analyst-data.json' -o case.json

git init -q PyMISP
git -C PyMISP fetch -q --depth=1 https://github.com/MISP/PyMISP.git 19175a081a4672c256d5b44afac301d4377d5ba6
git -C PyMISP checkout -q --detach FETCH_HEAD

measure() {
    PYTHONPATH="$2" python "$here/check.py" case.json > "$1.json"
    diff -u "$here/results/$1.json" "$1.json"
    echo "$1 matched"
}

measure baseline ''
measure client "$work/PyMISP"
