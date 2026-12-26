# One-Line Recipe for the Perfect Grilled Cheese Sandwich

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/miamiacat/one-line-grilled-cheese/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/miamiacat/one-line-grilled-cheese/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

A deterministic Python entry for the make.fun **"One-Line Recipe for the Perfect Grilled Cheese Sandwich"** bounty. Using only the Python standard library and zero network access, `main.py` validates and writes a single cookable, 199-character ASCII recipe sentence (with no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## The Line (199 characters)

> Coat outsides of two 1/2-inch sourdough slices with 1 tbsp mayo, press in 2 tbsp grated Parmesan, sandwich 2 oz grated sharp cheddar and 1 oz Gruyere, cook on low 4 min covered, flip 3 min uncovered.

## How to Run

```bash
# Default output path (/output/entry.txt)
python3 main.py

# Custom output directory
MAKEFUN_OUTPUT_DIR=/tmp/grilled-cheese python3 main.py
cat /tmp/grilled-cheese/entry.txt
```

## Why It Should Win

- **Cookable verbatim:** Every step runs in exact stove-top order with realistic measurements (`two 1/2-inch` slices, `1 tbsp` mayo, `2 tbsp` grated Parmesan, `3 oz` total grated cheese, `7 min` total over low heat)—no vague slogans, no missing steps, no mid-pan juggling.
- **Concrete bread & cheese blend:** Sturdy, tangy `1/2-inch sourdough` holds up to rich molten cheese without collapsing; a 2:1 blend of `2 oz grated sharp cheddar` (bite and tang) and `1 oz Gruyere` (alpine nuttiness and silky stretch), grated for fast, even melting, delivers both flavor and pull.
- **High-performance crust fat & thermal control:** `1 tbsp mayo` on the `outsides` spreads evenly without tearing, resists burning better than butter, drives golden Maillard browning, and binds the crust. Cooking `on low 4 min covered` traps heat so the center melts completely; `flip 3 min uncovered` vents steam so both exteriors finish shatteringly crisp.
- **One unforgettable trick:** Pressing `2 tbsp grated Parmesan` directly into the mayo-coated exterior turns the bread's surface into a lacy, salty golden frico crust—instantly memorable, universally loved, and genuinely transformative.

See `CANDIDATES.md` for all 14 evaluated candidates and the scoring pass that selected this winner.
