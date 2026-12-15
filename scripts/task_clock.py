#!/usr/bin/env python3
"""Task clock: measures how long each task takes, so times are never invented.

Commands:
  start [--at "YYYY-MM-DD HH:MM:SS"]  start a clock (does nothing if one runs)
  status                              print how long the running clock has gone
  stop                                stop the clock and print the FINISHED banner
  line                                print the CHANGELOG timing line

The clock lives inside the shared .git folder, so every working folder of the
repository sees the same clock and it never shows up as a changed file.
Environment overrides (used by the tests): TASK_CLOCK_FILE, TASK_CLOCK_NOW.
"""

import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

FMT = "%Y-%m-%d %H:%M:%S"
WIDTH = 62


def state_file() -> Path:
    if os.environ.get("TASK_CLOCK_FILE"):
        return Path(os.environ["TASK_CLOCK_FILE"])
    here = Path(__file__).resolve().parent
    common = subprocess.run(
        ["git", "rev-parse", "--git-common-dir"],
        cwd=here, capture_output=True, text=True, check=True,
    ).stdout.strip()
    return (here / common).resolve() / "task_clock"


def now() -> datetime:
    if os.environ.get("TASK_CLOCK_NOW"):
        return datetime.strptime(os.environ["TASK_CLOCK_NOW"], FMT)
    return datetime.now().replace(microsecond=0)


def zone() -> str:
    return datetime.now().astimezone().tzname() or ""


def read_state() -> dict:
    path = state_file()
    if not path.exists():
        return {}
    pairs = (line.split("=", 1) for line in path.read_text().splitlines() if "=" in line)
    return {key: datetime.strptime(value, FMT) for key, value in pairs}


def write_state(state: dict) -> None:
    path = state_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{k}={v.strftime(FMT)}\n" for k, v in state.items()))


def hms(seconds: int) -> str:
    return f"{seconds // 3600:02d}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}"


def banner(title: str, *lines: str) -> str:
    rows = [f"  {title}", *(f"      {line}" for line in lines)]
    body = "\n".join(f"║{row.ljust(WIDTH)}║" for row in rows)
    return f"╔{'═' * WIDTH}╗\n{body}\n╚{'═' * WIDTH}╝"


def fail(message: str) -> int:
    print(f"ERROR: {message}", file=sys.stderr)
    return 1


def cmd_start(args: list) -> int:
    state = read_state()
    if "start" in state and "finish" not in state:
        print(f"A task clock is already running since {state['start'].strftime(FMT)}.")
        return 0
    start = now()
    if args[:1] == ["--at"] and len(args) == 2:
        start = datetime.strptime(args[1], FMT)
    write_state({"start": start})
    print(banner("⏱  TASK STARTED", f"{start.strftime(FMT)}  {zone()}"))
    return 0


def running() -> dict:
    state = read_state()
    if "start" not in state:
        raise LookupError("No task clock has been started. Run: scripts/task_clock.sh start")
    return state


def cmd_status(_args: list) -> int:
    try:
        state = running()
    except LookupError as error:
        return fail(str(error))
    end = state.get("finish", now())
    seconds = int((end - state["start"]).total_seconds())
    print(f"Task clock running for {hms(seconds)} (started {state['start'].strftime(FMT)}).")
    return 0


def cmd_stop(_args: list) -> int:
    try:
        state = running()
    except LookupError as error:
        return fail(str(error))
    state.setdefault("finish", now())
    write_state(state)
    seconds = int((state["finish"] - state["start"]).total_seconds())
    print(banner(
        "⏱  TASK FINISHED",
        f"Started:  {state['start'].strftime(FMT)}  {zone()}",
        f"Finished: {state['finish'].strftime(FMT)}  {zone()}",
        f"Duration: {hms(seconds)}  ({seconds} seconds)",
    ))
    return 0


def cmd_line(_args: list) -> int:
    try:
        state = running()
    except LookupError as error:
        return fail(str(error))
    end = state.get("finish", now())
    seconds = int((end - state["start"]).total_seconds())
    print(f"**Started:** {state['start'].strftime(FMT)} · **Finished:** "
          f"{end.strftime(FMT)} · **Duration:** {hms(seconds)}")
    return 0


COMMANDS = {"start": cmd_start, "status": cmd_status, "stop": cmd_stop, "line": cmd_line}


def main(argv: list) -> int:
    if not argv or argv[0] not in COMMANDS:
        return fail(f"Usage: task_clock.sh {{{'|'.join(COMMANDS)}}}")
    return COMMANDS[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
