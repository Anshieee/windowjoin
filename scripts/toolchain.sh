#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Set RUNNER_TEMP to a temporary build directory}"
mkdir -p "$RUNNER_TEMP/blood"
cd "$RUNNER_TEMP/blood"
name=blood-0.0.25-linux-x86_64.tar.gz
curl --fail --location --retry 3 --silent --show-error "https://github.com/anomalyco/blood/releases/download/v0.0.25/$name" -o "$name"
echo "0c5e90877eda2a174500dbe02f37b35b0c5e771a7e60919b3eb42cb517fd7e84  $name" | sha256sum -c -
tar -xzf "$name"
compiler=$(find . -type f -name blood -path '*/bin/blood' -print -quit)
test -x "$compiler"
if [[ "$compiler" != "./bin/blood" ]]; then
    ln -s "$(dirname "$compiler")" bin
fi
bin/blood version
