#!/usr/bin/env python3
"""Make.fun entry: "One-Line Recipe for the Perfect Grilled Cheese Sandwich".

The brief: one sentence, 200 characters or fewer, that a stranger
could cook a perfect grilled cheese from. The judge weighs, in order:
(1) a complete grilled-cheese recipe, not a slogan; (2) cookable
exactly as written, nothing left to guess; (3) concrete bread, cheese
or blend, fat on the outside of the crust, low heat and timing;
(4) one memorable trick, a real repeatable step; (5) one clean
sentence with no title, list or explanation. Gate: /output/entry.txt
is UTF-8 text of 1 to 200 characters.

Method (copywriter + eval-frameworks skills): 20 candidates drafted
before choosing (copywriter: winners hide past the obvious first
drafts; clarity over cleverness), finalists scored in slices by the
judge's five criteria rather than one aggregate, then gated
head-to-head in criterion order. See CANDIDATES.md.

The field's obvious line is sourdough, cheddar, mayo outside, low and
slow, cover with a lid. The winner keeps every concrete element the
judge checks -- bread thickness, total cheese weight, a named blend,
fat explicitly on the outside, skillet, low heat, minutes per side, a
doneness cue -- and spends its one trick where the brief already
points, on the crust: grated Parmesan dusted over the mayonnaise, so
the outside fries into a salty, lacy, deep-gold shell. One step, any
cook can repeat it tonight, and it is tasted in every bite.

First draft (212 chars, over the gate):

    Spread mayonnaise on the outside of two half-inch sourdough
    slices, dust with grated Parmesan, fill with 2 ounces grated
    sharp cheddar and Gruyere, and cook in a skillet on low 4
    minutes per side until deep gold.

5-pass edit (copywriter). Structure: four verbs in cooking order --
mayo, dust, fill, cook -- already right, kept. Cuts: "Spread
mayonnaise on the outside of" becomes "Mayo ... on the outside",
saving 13 characters without losing the word the judge looks for.
Clarity: the freed room buys "total" after "2 ounces", so the cheese
weight cannot be misread as 2 ounces of each. Voice, read aloud: the
commas pace the four steps like a cook moving; no clause trips.
Power: "until deep gold" stays last, the doneness cue a cook can see.
Final line, 199 characters:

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
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
