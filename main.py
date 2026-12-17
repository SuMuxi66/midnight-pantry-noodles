"""Emit one midnight pantry recipe card."""

from pathlib import Path

TEXT = """2 A.M. SOY-BUTTER EGG NOODLES — serves 1, 8 minutes
Ingredients: 90g dry noodles or spaghetti, 1 egg, 15g butter, 10g soy sauce, 5g sugar, 5g vinegar or lemon, 2g chilli flakes, 1 garlic clove (or 1g powder), 30g frozen peas or sweetcorn, black pepper.
Ratio to remember: soy : sugar : acid = 2 : 1 : 1, butter equal to all three.
1. Boil noodles in well-salted water; add peas for the last 60 seconds. Save 120g pasta water, drain early while still firm.
2. In the hot pan melt butter, fry garlic and chilli 30 seconds, then soy, sugar and vinegar until glossy.
3. Noodles in with 60g pasta water; toss hard 60 seconds so the starch turns it to sauce.
4. Off heat, stir in the beaten egg a little at a time for a silky coat, loosening with more water if needed.
Pro tip: egg off the heat is the whole trick — on the heat you get scramble, off it you get midnight carbonara."""


def main() -> None:
    assert 600 <= len(TEXT) <= 950
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
