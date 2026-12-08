#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a two-sentence BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt. Python standard library only; deterministic output.
"""

import os

ENTRY = (
    "Tomorrow BTC breaks $46,000 and slides to $44,500 after the Fed "
    "hikes 25bp to 4.00-4.25% and Warsh's dot plot signals another hike in "
    "2027, extending the 20% weekly slide. "
    "A daily close back above $48,750 kills the call."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
