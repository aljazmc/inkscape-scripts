#!/bin/bash
#
# Install a package in the image a CI job runs in: <debian package> with
# apt-get, or <alpine package> with apk, as root or with sudo or doas.
#
# .github/install.sh <debian package> <alpine package>

debian=${1:?usage: install.sh <debian package> <alpine package>}
alpine=${2:?usage: install.sh <debian package> <alpine package>}

as_root=()
if [ "$(id -u)" -ne 0 ]; then
    if command -v doas > /dev/null; then as_root=(doas); else as_root=(sudo); fi
fi

if command -v apk > /dev/null; then
    "${as_root[@]}" apk add --no-cache "$alpine"
else
    "${as_root[@]}" apt-get update &&
        "${as_root[@]}" apt-get install -y --no-install-recommends "$debian"
fi
