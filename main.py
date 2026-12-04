#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline -- crypto's obituary -- to
/output/entry.txt. Pure standard library, deterministic, no network,
no input files: the headline is the entry.
"""

import os

HEADLINE = "CRYPTO DEAD AT 17; SURVIVED BY 40,000 COINS NOBODY CAN SELL"


def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-200 chars, one
    # line, not only whitespace. Fail loudly instead of shipping invalid.
    assert 1 <= len(HEADLINE) <= 200, "headline out of gate bounds"
    assert "\n" not in HEADLINE and HEADLINE.strip(), "headline must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
