#!/usr/bin/env python3
"""Runs on every prompt: starts a task clock if none runs, else reports elapsed time.

Whatever this prints is shown to Claude with the prompt, so the start time is
measured by the machine and a mid-task question does not reset it.
A clock that was stopped belongs to a finished task, so a new one is started.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import task_clock  # noqa: E402


def main() -> int:
    try:
        state = task_clock.read_state()
        if "start" in state and "finish" not in state:
            return task_clock.cmd_status([])
        task_clock.write_state({})
        return task_clock.cmd_start([])
    except Exception as error:  # the clock must never fail silently
        print(f"TASK CLOCK FAILED: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
