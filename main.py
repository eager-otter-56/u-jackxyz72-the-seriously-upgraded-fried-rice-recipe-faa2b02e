#!/usr/bin/env python3
"""Entry for make.fun: The Seriously Upgraded Fried Rice Recipe.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
The recipe: golden miso fried rice - egg yolks coat the cold rice grain by
grain before it hits the wok, a miso-black-vinegar sauce goes round the hot
rim, and the grains get 45 seconds of stillness against the metal for smoke.
"""
import os

TEXT = """GOLDEN MISO FRIED RICE (serves 2)
Rice: 3 cups cold day-old rice, clumps broken. Fresh: tray-spread 30 min.
Sauce: 1 Tbsp miso, 1 Tbsp soy, 1 tsp black vinegar, 1 tsp sugar, 1/2 tsp white pepper.
Protein: 150 g chicken thigh, bite-size.
Veg: 1 cup peas, 1 diced carrot, 4 spring onions, whites/greens apart.
Egg: 3 yolks stirred through rice till gold; whites beaten.
Aromatics: 3 garlic cloves, 1 Tbsp ginger, 2 Tbsp butter.
1. Wok smoking hot, 1 Tbsp oil; chicken 3 min till charred; out.
2. Whites, 30 sec, soft curds; out.
3. Butter, garlic, ginger, onion whites, 30 sec. Gold rice in; press flat 45 sec to char; toss 2 min.
4. Sauce round rim to sizzle; toss 1 min. Chicken, veg back; 1 min.
5. Off heat; fold in whites, scatter greens.
Variations: 1) Prawns (200 g), gochujang not miso. 2) Veggie: mushrooms (200 g), nori at end.
Tips: 1) Dry rice only: wet grains turn to mush. 2) Never crowd: small batches fry, a pile steams. 3) Stillness smokes: grains rest on hot metal before tossing."""


def main() -> None:
    # Gate (per competition.yaml): entry.txt is UTF-8 text of 1 to 1000
    # characters, not only white space.
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} chars, gate is 1-1000"
    assert TEXT.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
