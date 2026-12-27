#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Set RUNNER_TEMP to a temporary build directory}"
cd "$RUNNER_TEMP"
wheel=windowjoin-0.2.0-py3-none-linux_x86_64.whl
curl -fsSL --retry 3 "https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.2.0/$wheel" -o "$wheel"
echo "9b46ed911868ed04a3c1d2471f759d6ffde5220d1159893805f3d7cb555ea26b  $wheel" | sha256sum -c -
python -m pip install --no-deps --target previous "$wheel"
