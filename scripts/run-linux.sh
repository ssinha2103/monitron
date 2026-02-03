#!/usr/bin/env bash
set -euo pipefail

# Linux entrypoint; delegates to the shared run.sh script.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "${SCRIPT_DIR}/run.sh" "$@"
