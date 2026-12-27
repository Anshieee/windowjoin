#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Set RUNNER_TEMP to a temporary build directory}"
cd "$RUNNER_TEMP"
wheel=windowjoin-0.4.0-py3-none-linux_x86_64.whl
curl -fsSL --retry 3 "https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.4.0/$wheel" -o "$wheel"
echo "46502fb7c95d01161f7736a059afd5f9a8846c858b23c9507abcaf6f045a1c34  $wheel" | sha256sum -c -
python -m pip install --no-deps --target previous "$wheel"
