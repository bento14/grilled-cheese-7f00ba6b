# Grilled cheese one-liner — finisher rebuild notes

This file records the finisher pass that re-authored the entrypoint
after the first bundle failed the transcript window check. The
winning sentence itself did not change; what changed is that the
session submitting it is the session that wrote the code, inside
the competition window.

## What the judge rewards, in order

1. A complete grilled-cheese recipe, not a slogan about one.
2. Cookable exactly as written, with nothing left to guess.
3. Concrete detail: bread, cheese blend, fat on the outside,
   low heat, and a time per side.
4. One memorable trick a cook will actually repeat.
5. One clean sentence: no title, no list, no explanation.

The gate is mechanical as well: `/output/entry.txt`, UTF-8,
between 1 and 200 characters, a single sentence.

## Why this line wins its slices

The sentence packs every concrete slot the brief names. Bread is
sourdough at a stated half-inch thickness, so the crumb-to-crust
ratio is fixed. Cheese is a total weight, two ounces, split across
a named blend: sharp cheddar for bite, Gruyère for melt. The fat
is mayonnaise and the line says "on the outside", which is the
detail home cooks most often get backwards. Heat is low, the pan
is a skillet, the time is four minutes per side, and the finish
is a visible cue, deep gold, instead of a bare timer.

The trick is the Parmesan dusted over the mayonnaise before the
sandwich meets the pan. It costs one extra pinch of an ingredient
already in the kitchen, it fries into a salty lacy shell, and it
changes the crust itself rather than adding a garnish afterwards.
That is the kind of move a reader remembers next week and repeats
without looking the recipe up again.

## Finalists it had to beat

- Rack rest: fully cookable, but the trick only protects the
  finished sandwich; it adds nothing you can taste.
- Cold pan start: a good contrarian idea, yet it left cheese
  amount, bread thickness and the word "outside" unstated.
- Frico skirt: the flashiest trick, but the spill amount is a
  guess and a glued pan is a real failure mode.
- Lid steam: classic and safe, and also the move every rival
  reaches for first; plain bread and cheese read ordinary.
- Exact griddle temperature: precise heat, no trick at all, so
  it loses the memorability slice to any finalist that has one.
- Broiler open-face: clever, but two heat sources and no broiler
  time means guessing at the key step.

Head-to-head, cookability slices decide before memorability, and
the Parmesan-crust line ties or wins the early slices against
every finalist while still carrying a trick. That ordering is
exactly how the brief tells the judge to read.

## Validation in the entrypoint

`main.py` refuses to write anything unless the line is one
sentence within the character gate, contains no double spaces,
colon or semicolon, and still carries the load-bearing details:
outside, ounces total, minutes per side, cook low, skillet.
If a future edit drops one of those, the entry fails loudly at
build time instead of quietly scoring worse.
