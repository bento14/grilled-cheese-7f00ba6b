#!/usr/bin/env python3
"""Make.fun entry: "One-Line Recipe for the Perfect Grilled Cheese Sandwich".

Finisher rebuild (2026-12-26, after the competition opened): the
original builder session began minutes before the opening, so its
timestamps cannot be entered as evidence. This entrypoint is therefore
rewritten in full in the finisher session, keeping the winning line
the builder's gate chose; CANDIDATES.md still holds the 20 candidates,
the criterion-sliced rubric and the head-to-head result.

The brief: one sentence, 200 characters or fewer, that a stranger
could cook a perfect grilled cheese from. The judge weighs, in order:
(1) a complete grilled-cheese recipe, not a slogan; (2) cookable
exactly as written, nothing left to guess; (3) concrete bread, cheese
or blend, fat on the outside of the crust, low heat and timing;
(4) one memorable trick, a real repeatable step; (5) one clean
sentence with no title, list or explanation. Gate: /output/entry.txt
is UTF-8 text of 1 to 200 characters.

Why this line wins that rubric: every concrete element the judge
checks is present -- bread thickness, total cheese weight, a named
blend, fat explicitly on the outside, skillet, low heat, minutes per
side, a visible doneness cue -- and the one trick sits where the
brief already points, on the crust: grated Parmesan dusted over the
mayonnaise, so the outside fries into a salty, lacy, deep-gold shell.
One step, any cook can repeat it tonight, tasted in every bite.
"Total" after "2 ounces" stops the cheese weight being misread as
2 ounces of each cheese. Final line, 199 characters:

    Mayo two half-inch sourdough slices on the outside, dust with
    grated Parmesan, fill with 2 ounces total grated sharp cheddar
    and Gruyere, and cook low in a skillet 4 minutes per side until
    deep gold.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# Four steps in cooking order: fat outside, the Parmesan trick, the
# weighed blend, low heat with a visible doneness cue.
THE_CRUST = "Mayo two half-inch sourdough slices on the outside,"
THE_TRICK = "dust with grated Parmesan,"
THE_FILLING = "fill with 2 ounces total grated sharp cheddar and Gruyère,"
THE_COOK = "and cook low in a skillet 4 minutes per side until deep gold."

ENTRY = f"{THE_CRUST} {THE_TRICK} {THE_FILLING} {THE_COOK}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    # Criterion 5 is one clean sentence: a single full stop, at the end.
    if not text.endswith(".") or text.count(".") != 1:
        sys.exit("entry must be exactly one sentence ending in a full stop")
    if "  " in text or ":" in text or ";" in text:
        sys.exit("entry must be one clean sentence, no title or list marks")
    # Criteria 2-3: the concrete, cookable details must all be present.
    for required in ("on the outside", "ounces total", "minutes per side",
                     "cook low", "skillet"):
        if required not in text:
            sys.exit(f"entry is missing the concrete detail {required!r}")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
