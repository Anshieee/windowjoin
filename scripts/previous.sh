#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Set RUNNER_TEMP to a temporary build directory}"
cd "$RUNNER_TEMP"
wheel=windowjoin-0.5.0-py3-none-linux_x86_64.whl
curl -fsSL --retry 3 "https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.5.0/$wheel" -o "$wheel"
echo "b4f434fbe9b0b9d057c6fdac51c84830428deebd73d3d1de369f42fb23729fd3  $wheel" | sha256sum -c -
python -m pip install --no-deps --target previous "$wheel"
