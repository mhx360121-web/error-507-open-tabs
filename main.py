#!/usr/bin/env python3
"""Funniest Error Message for Real Life entry.

HTTP 507 means insufficient storage, which maps neatly onto a tired
brain full of unresolved thoughts. The unresponsive sleep tab gives
the technical wording a human problem and a clear final beat.
"""

import os

# One sentence, a realistic code, and fewer than twenty-five words.
LINE = (
    "Error 507: Insufficient storage — your brain has 214 open tabs, "
    "and the one labeled 'sleep' is not responding."
)

# Character ceiling from the sealed gate.
LIMIT = 180


def validate(text: str) -> str:
    """Strip, then return the exact message that will be submitted."""
    return text.strip()


def main() -> None:
    entry = validate(LINE)
    assert len(entry) <= LIMIT, f"error message is {len(entry)} characters"
    assert "\n" not in entry, "the error report must fit on one line"
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as log:
        log.write(entry)


if __name__ == "__main__":
    main()
