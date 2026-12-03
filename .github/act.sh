#!/bin/bash
#
# Run CI on localhost with act. The jobs that need Inkscape run in
# aljazmc/inkscape-alpine, the others in aljazmc/actions-alpine (see .actrc). If a
# job fails, all jobs run again in the -debian images, as act itself can't fall
# back. A run that only passes there says so. GitHub runs the same workflow on
# ubuntu-26.04, and the jobs that need Inkscape in a pinned inkscape-debian.
#
# Arguments go to act, e.g. .github/act.sh -j test-python

cd "$(dirname "$0")/.." || exit 1

# the images, pinned by tag and digest: raise them by hand, to the tags and
# digests on Docker Hub (.actrc pins the Alpine ones too)
ACTIONS_ALPINE=aljazmc/actions-alpine:3.24.4-20261130@sha256:dd7cbd2653f18a0cadc32138218ab3c6c84b1cb152ef6892e4f690d28bbba24b
INKSCAPE_ALPINE=aljazmc/inkscape-alpine:1.4.2-20261130@sha256:dbcab81e1d58829b7c7d3da13bd58d89cc07140403d1c114b0d3bcbe3e45e753
ACTIONS_DEBIAN=aljazmc/actions-debian:13.8-20261130@sha256:36baeabb09810cd38130966c32c70a68b5c9de875d93a24db38bbf57cd44f650
INKSCAPE_DEBIAN=aljazmc/inkscape-debian:1.4-20261130@sha256:c5918ff61fbc910cd9c702f0ec6fe516fe1132f92a79637aaf050f4d0045cbe1

# run <alpine|debian> [argument...]
run() {

    local system=$1
    shift
    if [ "$system" = alpine ]; then
        gh act -P "ubuntu-26.04=$ACTIONS_ALPINE" -P "inkscape=$INKSCAPE_ALPINE" "$@"
    else
        gh act -P "ubuntu-26.04=$ACTIONS_DEBIAN" -P "inkscape=$INKSCAPE_DEBIAN" "$@"
    fi

}

run alpine "$@"
code=$?
# done, or stopped with Ctrl+C
if [ "$code" -eq 0 ] || [ "$code" -gt 128 ]; then
    exit "$code"
fi

echo "FAILED in the Alpine images (exit code $code), trying the Debian ones" >&2
run debian "$@"
code=$?
if [ "$code" -eq 0 ]; then
    echo "PASSED in the Debian images, but FAILED in the Alpine ones" >&2
else
    echo "FAILED in the Alpine and the Debian images" >&2
fi
exit "$code"
