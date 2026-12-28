#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich (v2).

Method (copywriter + eval-frameworks): 20+ candidates drafted wide,
clarity over cleverness, 5-pass edit; finalists scored in slices by
the judge's five criteria in order — (1) complete recipe, (2)
cookable exactly as written, (3) concrete bread/cheese/fat/heat,
(4) one memorable repeatable trick, (5) one clean sentence — and
gated head-to-head against v1. v1 fell in round 2 because three
amounts were left to guess (mayo, Parmesan, cheese ratio inside
"2 ounces total"), "Mayo" was used as a verb, and there was no
molten-centre cue. v2 spends its characters fixing criterion 2
first: every amount and the cheese ratio are quantified, the verb
is proper, and doneness is gold AND molten, while keeping v1's
differentiated trick — grated Parmesan dusted over the mayonnaise
crust so it fries into a salty, lacy shell.
"""

import os

ENTRY = (
    "Spread 2 tsp mayo outside two 1/2-inch sourdough slices, dust "
    "with 1 tbsp grated Parmesan, fill with 1 oz each grated sharp "
    "cheddar and Gruy\u00e8re, and cook low 4 minutes per side until "
    "gold and molten."
)

REQUIRED = (
    "2 tsp mayo",        # fat amount, on the outside
    "1/2-inch sourdough",
    "1 tbsp grated Parmesan",  # the trick, quantified
    "1 oz each",         # cheese ratio, no guessing
    "sharp cheddar",
    "Gruy\u00e8re",
    "cook low",
    "4 minutes per side",
    "gold and molten",   # doneness cue, crust and centre
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"gate: {len(line)} chars, need 1-200")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("gate: exactly one sentence, ending in a full stop")
    if "\n" in line:
        raise ValueError("gate: one line only")
    for detail in REQUIRED:
        if detail not in line:
            raise ValueError(f"missing required detail: {detail!r}")
    # Second editing pass — stricter than the gate: no vague
    # quantities a cook would have to guess, no double spaces, no
    # stray punctuation, and the fat must be named as outside.
    for vague in ("some ", "a bit", "a little", "total grated",
                  "to taste", "until done", "  ", " ,", " ."):
        if vague in line:
            raise ValueError(f"vague or malformed wording: {vague!r}")
    if "outside" not in line.split("sourdough")[0]:
        raise ValueError("fat must be placed outside the bread")
    if line[0] != "S" or not line.startswith("Spread "):
        raise ValueError("open with the action verb")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{len(ENTRY)} chars: {ENTRY}")


if __name__ == "__main__":
    main()
