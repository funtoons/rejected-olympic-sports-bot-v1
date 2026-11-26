#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun bounty entry.

Writes one funny single-line sport the Olympics turned down to
/output/entry.txt. Deterministic, offline, standard library only:
the entry is a fixed string, so every run produces byte-identical output.
"""

import os

# The winning one-liner, chosen from 8 candidates by a 5-pattern checklist
# (final-beat reversal mandatory, specific mechanism + concrete number,
# cause-effect loop where it fits) and a mock-jury head-to-head in both orders.
ENTRY = "Synchronized Sighing: the team exhaled in perfect unison for 9.8 seconds; judges docked them for breathing."


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = ENTRY
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
