#!/bin/bash
#
# Run the Python tests under coverage, in the processes they start too (the
# builds and the exports), and print how much of scripts/ they reach; in CI
# also in the job summary. Needs coverage.py: python3-coverage on Debian,
# py3-coverage on Alpine. See .coveragerc.
#
# Run from anywhere: .github/coverage.sh

cd "$(dirname "$0")/.." || exit 1

python3 -c "import coverage" 2> /dev/null || {
    echo "coverage.py is required (python3-coverage or py3-coverage)" >&2
    exit 1
}

# every Python process started from here measures itself: a .pth file of the
# user's site-packages starts coverage, from the folder it is installed in,
# which Python may not have added yet when it reads the file
packages=$(python3 -c 'import coverage, os; print(os.path.dirname(os.path.dirname(coverage.__file__)))')
site=$(python3 -m site --user-site)
mkdir -p "$site"
pth="$site/inkscape_scripts_coverage.pth"
echo "import os, sys; os.environ.get('COVERAGE_PROCESS_START') and (sys.path.append('$packages') or __import__('coverage').process_startup())" > "$pth"
trap 'rm -f "$pth"' EXIT
export COVERAGE_PROCESS_START="$PWD/.coveragerc" COVERAGE_FILE="$PWD/.coverage"

rm -f .coverage .coverage.*
python3 -m coverage run -m unittest discover tests/py
status=$?
python3 -m coverage combine -q
python3 -m coverage report
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
    {
        echo "### Coverage of scripts/"
        echo
        python3 -m coverage report --format=markdown
    } >> "$GITHUB_STEP_SUMMARY"
fi
exit "$status"
