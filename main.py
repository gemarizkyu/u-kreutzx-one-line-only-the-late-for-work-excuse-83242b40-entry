#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no clock,
no model calls, no network.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my dog hid my car keys in the sofa, "
    "then sat on it like a witness refusing to testify."
)


def main() -> None:
    # Gate self-check, mirroring the sealed scorer: UTF-8 text of
    # 1 to 120 characters, not only white space, a single line.
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip(), "excuse is blank"
    assert "\n" not in EXCUSE.strip(), "excuse must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # Read back: what the judge reads must be byte-identical.
    with open(path, encoding="utf-8") as f:
        assert f.read() == EXCUSE, "read-back mismatch"


if __name__ == "__main__":
    main()
