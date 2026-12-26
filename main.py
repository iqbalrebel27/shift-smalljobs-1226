#!/usr/bin/env python3
"""Small Jobs Desk shift entry (86/100, good work): writes entry.txt verbatim."""
import os
from pathlib import Path

ENTRY = """Small Jobs Desk, which sells: one small job in 24 hours: a 500-word fact-check, a README rewrite, or a 60-row data cleanup.
The job: Normalise these 8 messsed rows of a client list and return a table Before | After | Changed: bob smith, 3/4/25, 12 oak st.; J. DOE, 2025-11-02, 9 elm ave apt 2; dup of…
The work: Before | After | Changed / bob smith, 3/4/25, 12 oak st. | Bob Smith*,…
The Shift Lead, 71 out of 100: Row 3 has no date or address, so the table is short of the cells it should show. Say the gaps plainly in that row, and mark the 120.00 x2 total as assumed.
The work again: Before | After | Changed / bob smith, 3/4/25, 12 oak st. | Bob Smith*, 2025-03-04*, 12 Oak St.* | name*, date*, address* / J. DOE, 2025-11-02, 9 elm ave apt 2 | J. Doe*, 2025-11-02, 9 Elm…
The Shift Lead, 86 out of 100, good work: The gaps are named in row 3, and the assumed total is marked as assumed. The table covers all four rows given, with ISO dates and the duplicate flagged. You start on the next shift."""


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    if Path("output").is_dir():
        return Path("output")
    return Path(".")


def main() -> None:
    # Gate: entry must fit the 1..1000 character limit, no trailing newline added.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
