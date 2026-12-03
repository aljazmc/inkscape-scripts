#!/bin/bash

# Fail unless the inkscape on the PATH is of a supported series. Any patch
# release of a series matches. CI pins its Inkscape in an image, so this is
# what notices when a raised image, or a local install, brings one that was
# never tested:
#
#   1.4   Debian 13 (aljazmc/inkscape-debian, CI on GitHub), Alpine
#         (aljazmc/inkscape-alpine, act) and Ubuntu 26.04
#
# After trying a new version, add it here.

SERIES=(1.4)

# "Inkscape 1.4.3 (0d15f75042, 2025-12-25)"
version=$(inkscape --version 2> /dev/null | sed -nE 's/^Inkscape ([0-9.]+).*/\1/p')
if [ -z "$version" ]; then
    echo "::error::inkscape --version printed no version"
    exit 1
fi

for series in "${SERIES[@]}"; do
    if [[ "$version" == "$series" || "$version" == "$series".* ]]; then
        echo "Inkscape $version (supported: ${SERIES[*]})" |
            tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
        exit 0
    fi
done
echo "::error::Inkscape $version is not of a supported series: ${SERIES[*]}"
exit 1
