#!/usr/bin/env python3
"""Write one excuse your alarm clock would give to /output/entry.txt.

Entry for the make.fun bounty "One Excuse Your Alarm Clock Would Give"
($2, https://make.fun/bounty/u-mellow-orca-60-1687-one-excuse-your-alarm-clock-a90b743d),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: written exactly as the alarm
clock would file it — short, formal, completely unrepentant. The clock
states the facts, keeps its own record spotless, and hands the blame
back in the last words.
"""

import os
from pathlib import Path

LINE = (
    "Re: your lateness \u2014 I rang at 7:00 and was snoozed nine times. "
    "I remain punctual; the delay was entirely yours."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
