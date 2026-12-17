"""A stovetop vanilla-coffee room scent from plain kitchen stock.

Coffee gives the depth, a split vanilla pod the silk, orange peel a
bright edge, and a whisper of cocoa and brown sugar rounds it into
something closer to a hotel lobby than a breakfast table.
"""

from pathlib import Path

RECIPE = """Velvet Lobby: Vanilla-Coffee Room Scent

You need: 500 ml water, 3 tbsp coarse coffee grounds, 1 vanilla pod
split lengthwise (or 2 tsp vanilla sugar), 1 wide strip of orange
peel, 1 cinnamon stick, 1 tsp cocoa powder, 1 tsp brown sugar, and
a pinch of fine salt.

1. Put everything in a small saucepan and bring just to a simmer.
2. Drop to the lowest heat; steam gently 20 minutes, topping up
   with 100 ml hot water if it falls below halfway. Never boil hard.
3. Strain into a heatproof bowl and set it where air moves; refresh
   with 2 tbsp hot water hourly, reheating 5 minutes to revive it.

Scent: warm espresso softened by vanilla cream, orange zest lifting
the top, cocoa and cinnamon lingering like polished wood. Room scent
only: do not drink it or put it on skin."""


def build_recipe() -> str:
    # Water-based simmer only: nothing flammable, nothing for skin.
    assert len(RECIPE) <= 800, len(RECIPE)
    return RECIPE


def main() -> None:
    text = build_recipe()
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
