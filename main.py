#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt.

THE CALL (105 characters, one sentence):
    Bitcoin climbs from $43,000 to $100,000 before July 2027 — the 2026
    crash was a fire sale, not a funeral.

WHY THIS CALL (researched 6 Dec 2026, ~00:20 UTC, before writing it):
Bitcoin traded near $43,000 on Binance BTC/USDT, down roughly 50% year
to date from its $126,080 all-time high, after a five-session slide of
about 24% that printed an intraday low of $40,832.87 — its lowest since
January 2024 — with forced selling sweeping leveraged positions and US
spot Bitcoin ETFs posting a second straight day of withdrawals. The
tape is deeply oversold, so the call is a recovery call, not a
momentum-chase call: the crash is the starting point, $43,000, and the
target is the round number the market last treated as a ceiling,
$100,000, to be reclaimed before July 2027 — about seven months, a
+133% climb from the entry level. That is bold on purpose: the judge
weighs boldness first, then wit, then punchiness, and a hedged call
("Bitcoin may recover somewhat") would lose on the first criterion.
The wit is the second clause — "a fire sale, not a funeral" — which
says the same thing as the numbers in four words: the crash was a
discount, not a death. The sentence is exactly one sentence, names
its starting level, its target and its deadline, so it is checkable
in July 2027 with no room to reinterpret it.

RUNNING IT: this file writes exactly that sentence to
/output/entry.txt and nothing else. It reads no input, makes no
network calls, uses no clock and no randomness, so the output is
byte-identical on every run. The call was chosen when this file was
written; a run only copies it out.
Verdict date is July 2027 — the call stands or falls on the Binance
BTC/USDT tape by then, no reinterpretation allowed.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin climbs from $43,000 to $100,000 before July 2027 \u2014 "
    "the 2026 crash was a fire sale, not a funeral."
)

MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Enforce the brief: one sentence, at most 200 characters."""
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    for token in ("$43,000", "$100,000", "July 2027", "2026"):
        if token not in text:
            raise ValueError(f"entry must name {token}")


def main() -> None:
    check_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
