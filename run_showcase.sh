#!/usr/bin/env bash
# Public, safe demo runner (macOS/Linux). No API keys, no network, no live orders.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
python showcase.py "$@"
