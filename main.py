"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Culinary choices:
- Bread: Two 1/2-inch sourdough slices provide tangy chew and enough structural
  crumb to hold molten cheese without turning soggy or tearing.
- Cheese blend: A 2:1 mix of 2 oz grated sharp cheddar and 1 oz grated Gruyere
  balances bold, tangy cheddar bite with Gruyere's nutty alpine richness and
  silky stretch. Grating both ensures fast, even melting before the crust burns.
- Crust fat: 1 tbsp mayonnaise coated on the outsides spreads evenly without
  tearing, tolerates skillet heat better than butter, drives uniform Maillard
  browning, and acts as an edible binder for the exterior crust.
- Thermal control: Cooking on low heat for 4 minutes covered traps heat to melt
  the cheese all the way through; flipping for 3 minutes uncovered lets steam
  escape so both crusts finish shatteringly crisp.
- Signature trick: Pressing 2 tbsp finely grated Parmesan directly into the
  mayo-coated outsides creates a salty, lacy golden frico shell right on the
  bread.
"""

import os
from pathlib import Path

RECIPE = (
    "Coat outsides of two 1/2-inch sourdough slices with 1 tbsp mayo, "
    "press in 2 tbsp grated Parmesan, "
    "sandwich 2 oz grated sharp cheddar and 1 oz Gruyere, "
    "cook on low 4 min covered, flip 3 min uncovered."
)


def validate_recipe(text: str) -> None:
    """Strictly validate that the recipe meets all bounty and format rules."""
    assert isinstance(text, str), "Recipe must be a string"
    assert 1 <= len(text) <= 200, f"Expected 1-200 chars, got {len(text)}"
    assert text.isascii(), "Recipe must be pure ASCII"
    assert text == text.strip(), "Recipe must have no leading or trailing whitespace"
    assert all(32 <= ord(ch) <= 126 for ch in text), (
        "Recipe must contain only single-line printable ASCII characters"
    )
    assert "  " not in text, "Recipe must not contain consecutive spaces"
    assert text[0].isupper(), "Recipe sentence must start with a capital letter"
    assert text.endswith("."), "Recipe must end with a single period"
    assert text.count(".") == 1, "Recipe must be exactly one sentence with one period"
    assert "!" not in text and "?" not in text and ";" not in text, (
        "Recipe must be a single declarative/imperative sentence without extra terminators"
    )


def main() -> None:
    validate_recipe(RECIPE)
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_dir) if raw_dir else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    payload = RECIPE.encode("utf-8")
    assert len(payload) <= 200, f"UTF-8 payload exceeds 200 bytes: {len(payload)}"
    output_path.write_bytes(payload)
    assert output_path.read_bytes() == payload, "Written file bytes do not match payload"


if __name__ == "__main__":
    main()
