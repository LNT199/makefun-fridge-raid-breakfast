"""Hiss-Butter Eggs & Blistered Pea-Smash — a $5 student fridge-raid breakfast."""

import os

RECIPE = """Hiss-Butter Eggs & Blistered Pea-Smash
8 min | ~$1.90 | ~39g protein per serving | Serves 1

Ingredients (total ~39g protein):
- 3 large eggs (18g)
- 150g plain Greek yogurt (14g)
- 80g frozen peas (4g)
- 1 slice bread, torn (3g)
- 1 tbsp butter
- 1/2 tsp chili flakes
- 1/4 tsp garlic powder
- 1/4 tsp salt
- 1/4 tsp black pepper

1. Spread the yogurt with half the salt and pepper in a shallow bowl; keep it cold.
2. Melt half the butter in a skillet on medium-high. Drop in the frozen peas and leave untouched for 90 seconds until they stop spitting and blister dark green. Smash half coarsely with a spoon, then mound them on the yogurt.
3. Melt the remaining butter with the chili flakes and garlic powder. Crack in the eggs, add the remaining salt, and cover for 2 minutes until the whites set crisp-edged and the butter foams nutty and fragrant.
4. Slide the eggs and foaming butter straight onto the cold yogurt — listen for the sharp hiss — and scoop it up with the torn bread."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print(f"\n[written {len(RECIPE)} characters to {path}]")


if __name__ == "__main__":
    main()
