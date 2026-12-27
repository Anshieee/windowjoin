#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Set RUNNER_TEMP to a temporary build directory}"
cd "$RUNNER_TEMP"
wheel=windowjoin-0.3.0-py3-none-linux_x86_64.whl
curl -fsSL --retry 3 "https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.3.0/$wheel" -o "$wheel"
echo "4aca6f7edb8f20051742ebf6108d3df35814aaa3ef1ab93de4ab802ca059cccf  $wheel" | sha256sum -c -
python -m pip install --no-deps --target previous "$wheel"
