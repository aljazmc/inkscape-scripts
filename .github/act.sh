#!/bin/bash
#
# Run CI on localhost with act. The jobs that need Inkscape run in
# aljazmc/inkscape-alpine and, if a job fails, all jobs run again with
# aljazmc/inkscape-debian, as act itself can't fall back. A run that only passes
# there says so. The other jobs always run in aljazmc/actions-debian (see
# .actrc). GitHub runs the same workflow on ubuntu-latest.
#
# Arguments go to act, e.g. .github/act.sh -j test-python

cd "$(dirname "$0")/.." || exit 1

# run <alpine|debian> [argument...]
run() {

    local system=$1
    shift
    gh act -P "inkscape=aljazmc/inkscape-$system:latest" "$@"

}

run alpine "$@"
code=$?
# done, or stopped with Ctrl+C
if [ "$code" -eq 0 ] || [ "$code" -gt 128 ]; then
    exit "$code"
fi

echo "FAILED with aljazmc/inkscape-alpine (exit code $code), trying aljazmc/inkscape-debian" >&2
run debian "$@"
code=$?
if [ "$code" -eq 0 ]; then
    echo "PASSED with aljazmc/inkscape-debian, but FAILED with aljazmc/inkscape-alpine" >&2
else
    echo "FAILED with aljazmc/inkscape-alpine and aljazmc/inkscape-debian" >&2
fi
exit "$code"
