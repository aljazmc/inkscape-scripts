#!/bin/bash
#
# Install Debian packages with apt-get, as root or with sudo, in the images of
# CI (aljazmc/*-debian) and on the runner alike:
#
# .github/install.sh <package>...

[ $# -gt 0 ] || { echo "usage: install.sh <package>..." >&2; exit 1; }
as_root=()
[ "$(id -u)" -ne 0 ] && as_root=(sudo)
"${as_root[@]}" apt-get update && "${as_root[@]}" apt-get install -y --no-install-recommends "$@"
