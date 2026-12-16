"""The 2 AM Three-Ingredient Snack Recipe Contest entry.

Writes one short recipe to /output/entry.txt. Pure standard library.
"""

from pathlib import Path

ENTRY = """Sleepy Elvis Pocket

Ingredients (exactly 3):
1. 1 flour tortilla
2. 2 tablespoons peanut butter
3. 1 ripe banana

Steps:
1. Spread the peanut butter over half the tortilla.
2. Slice the banana on top, fold the tortilla closed, and press the edges.
3. Toast in a dry pan over medium heat, about 2 minutes per side, until crisp, spotted, and warm through.
4. Rest 1 minute, then eat with your hands.

Crisp outside, molten peanut butter, jammy banana: sweet, salty, and finished before you fully wake up.
"""


def main() -> None:
    # Gate from the kit rules: UTF-8 text of 1 to 600 characters.
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    assert ENTRY.strip()
    for ingredient in ("flour tortilla", "peanut butter", "ripe banana"):
        assert ingredient in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    # Read back and verify exactly what the judge will see.
    written = output.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 600
    print(f"wrote {len(written)} characters to {output}")


if __name__ == "__main__":
    main()
