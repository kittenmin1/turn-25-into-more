#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line - make.fun entry.

The entry is one line (at most 240 characters) written to
``/output/entry.txt``: a concrete plan a stranger with $25 and
one week could actually follow.

    Buy 10 thrift-store denim jackets at $2.50 each Monday, wash
    and photograph them, list at $15 on resale apps by Tuesday;
    even 4 sold by Sunday is $60, and unsold stock relists free
    next week.

Why this plan, against the judge's order of criteria: the $25 is
fully split (10 x $2.50) on a named, buyable item; the resale
price and the week's arithmetic are stated and checkable (4 of
10 sold already more than doubles the money, all 10 is $150);
the first step happens Monday morning; and the fallback is in
the line - unsold jackets relist free, so a slow week loses
nothing but time.

The program is deterministic and offline: it writes the line,
reads it back, and checks it against the gate (UTF-8 text, 1 to
240 characters, not only whitespace) before reporting.
"""

import os
import sys

LINE = (
    "Buy 10 thrift-store denim jackets at $2.50 each Monday, wash and "
    "photograph them, list at $15 on resale apps by Tuesday; even 4 "
    "sold by Sunday is $60, and unsold stock relists free next week."
)

MAX_CHARS = 240  # the gate: entry.txt holds 1..240 characters


def output_path() -> str:
    """Return the harness output path, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def validate(text: str) -> None:
    """Check the line against the gate before it is delivered."""
    if not text or not text.strip():
        raise ValueError("the line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the line is {len(text)} characters, over the 240 gate")
    text.encode("utf-8")  # raises if the text cannot be UTF-8


def main() -> int:
    validate(LINE)
    target = output_path()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise IOError("the written file does not match the line")
    validate(written)  # gate-check the file exactly as delivered
    print(f"wrote {target} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
