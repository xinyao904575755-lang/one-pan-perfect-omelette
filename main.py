"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt.
The recipe is a single deterministic string: exact amounts for the eggs,
the fillings and the extras, step-by-step cooking with times and heat,
two variation ideas, and three tips for a fluffy, golden omelette.
"""

import os
import sys

RECIPE = """Golden Feta & Roasted-Pepper Omelette
Serves 1; 10 min; one 20 cm pan.
You need: 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch pepper, 15 g butter, 30 g feta, 25 g diced roasted red pepper, 1 tbsp chopped chives.
1. Beat eggs, water, salt, pepper 20 sec, just until blended.
2. Heat pan medium-low 1 min; melt butter 30 sec until foaming; swirl.
3. Add eggs. Wait 20 sec, push set edges to centre 40 sec, tilting pan so raw egg runs out.
4. Top still glossy: scatter feta, pepper, half the chives on one half; cook 30 sec.
5. Fold empty half over, slide onto a warm plate, rest 30 sec, top with rest of chives.
Variations: 1) Harissa-halloumi: 30 g grated halloumi for feta, 1/2 tsp harissa whisked into eggs. 2) Green garden: 30 g peas + 20 g spinach for pepper, 1/2 tsp lemon zest.
Tips: 1) Medium-low heat + cold water = fluffy, never rubbery. 2) Remove while top still shines; it finishes on the plate. 3) Warm fridge-cold filling first, so it never cools the eggs."""

# The house gate: /output/entry.txt must be UTF-8 text of 1 to 1000
# characters, not only white space.
assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
assert RECIPE.strip(), "recipe must not be only white space"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Fail loudly with a clear message if the output directory cannot be
    # created or written to, instead of dying on a raw traceback later.
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as e:
        print(f"ERROR: cannot create output dir {out_dir}: {e}", file=sys.stderr)
        return 1
    if not os.access(out_dir, os.W_OK):
        print(f"ERROR: output dir {out_dir} is not writable", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    # Write exactly RECIPE with no trailing newline, so the gated
    # character count stays at len(RECIPE) (976).
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    # Read back and verify the written file matches RECIPE exactly;
    # a truncated or altered write must fail loudly, not silently pass.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RECIPE:
        print(
            f"ERROR: read-back mismatch in {out_path}: "
            f"wrote {len(RECIPE)} chars, read back {len(written)}",
            file=sys.stderr,
        )
        return 1
    print(f"Wrote {len(RECIPE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
