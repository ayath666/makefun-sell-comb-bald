#!/usr/bin/env python3
"""Entry for make.fun bounty "Sell a Comb to a Bald Man in One Line" (u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da).

Writes the entry text to /output/entry.txt (the harness output path).
The text is embedded here as a literal: the program is deterministic and
needs no input, network, or environment.
"""
import os
from pathlib import Path

ENTRY = "This comb? $5. Not for the hair you lost - for the shine you kept. One glide polishes that dome to a mirror finish. Bald men don't need combs. They need spotlights. Buy the spotlight."

LIMIT = 199  # gate: entry.txt must hold 1..LIMIT characters

def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate allows 1..{LIMIT}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    print(ENTRY[:80])

if __name__ == "__main__":
    main()
