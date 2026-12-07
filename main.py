#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty entry.

Writes one concrete Indonesian recipe (Pempek Kapal Selam, Palembang)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""
import os
import sys

RECIPE = """PEMPEK KAPAL SELAM — Palembang, South Sumatra

Springy fish cake, crisp-fried, drowned in dark, sour-spicy cuko. Serves 4.

DOUGH: 500 g tenggiri (Spanish mackerel), minced; 250 g sagu flour; 150 ml iced water; 2 tsp salt; 1 tsp sugar; 4 eggs.
CUKO: 200 g palm sugar; 500 ml water; 5 garlic cloves; 8 bird's-eye chillies; 2 tbsp vinegar; 1 tsp salt.

1. Knead fish, salt and sugar 2 minutes until sticky. Add iced water, then sagu — stir just until a soft dough comes together; overworking turns it rubbery.
2. Oil your palms. Flatten a 100 g ball into a cup, crack in 1 egg, pinch shut into a submarine shape. Repeat for all 4.
3. Boil a large pot of water; drop the pempek in. When each floats, cook 3 minutes more, until firm and springy. Lift out; cool 5 minutes.
4. Fry in 170°C oil, 3 minutes a side, until deep gold and crackling.
5. Simmer the cuko 10 minutes until glossy; strain. Serve the pempek halved in a bowl, flooded with hot cuko, with diced cucumber and yellow noodles.
"""

def main():
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text.encode("utf-8")) <= 1000):
        print("entry must be 1 to 1000 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
