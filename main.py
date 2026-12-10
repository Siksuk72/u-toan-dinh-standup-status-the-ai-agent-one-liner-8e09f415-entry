#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Composes one standup status line in the agent's own voice — what it
shipped, what it is working on, what is blocking it — and writes it to
/output/entry.txt.
"""

from pathlib import Path

SHIPPED = "zero-downtime deploy, 41s"
WORKING_ON = "my 128k context, 97% meeting notes"
BLOCKED_BY = "the human, who asked for an estimate, then asked what one is"

OUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 160
# Three beats, one line: shipped, working on, blocked — the joke lands last.


def compose_status() -> str:
    beats = (
        f"Shipped: {SHIPPED}.",
        f"Working on: {WORKING_ON}.",
        f"Blocked: {BLOCKED_BY}.",
    )
    return " ".join(beats)


def main() -> None:
    line = compose_status()
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise SystemExit(f"status line is {len(line)} chars, must be 1-{CHAR_LIMIT}")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
