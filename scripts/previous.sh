#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?Set RUNNER_TEMP to a temporary build directory}"
cd "$RUNNER_TEMP"
wheel=windowjoin-0.1.0-py3-none-linux_x86_64.whl
curl -fsSL --retry 3 "https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.1.0/$wheel" -o "$wheel"
echo "76da6bea2e88f7f4fecf9ee2ddd8fc2015db04ff94cb78b93ce933448b790d1d  $wheel" | sha256sum -c -
python -m pip install --no-deps --target previous "$wheel"
