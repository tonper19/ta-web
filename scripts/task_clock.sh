#!/usr/bin/env bash
# Task clock. Usage: scripts/task_clock.sh {start|status|stop|line}
# All the work is done by task_clock.py next to this file.
set -euo pipefail
exec python3 "$(dirname "$0")/task_clock.py" "$@"
