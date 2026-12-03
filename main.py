#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - Golden Feta & Roasted-Pepper Omelette.

Writes the recipe to <OUTPUT_DIR>/entry.txt (default /output).
"""

import os
import sys

# --- recipe content, kept as small labelled chunks -----------------------

TITLE = "Golden Feta & Roasted-Pepper Omelette"
META = "Serves 1; 10 min; one 20 cm pan."
PANTRY = (
    "You need: 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch pepper, "
    "15 g butter, 30 g feta, 25 g diced roasted red pepper, 1 tbsp chopped chives."
)
METHOD = [
    "1. Beat eggs, water, salt, pepper 20 sec, just until blended.",
    "2. Heat pan medium-low 1 min; melt butter 30 sec until foaming; swirl.",
    "3. Add eggs. Wait 20 sec, push set edges to centre 40 sec, tilting pan so raw egg runs out.",
    "4. Top still glossy: scatter feta, pepper, half the chives on one half; cook 30 sec.",
    "5. Fold empty half over, slide onto a warm plate, rest 30 sec, top with rest of chives.",
]
EXTRAS = [
    "Variations: 1) Harissa-halloumi: 30 g grated halloumi for feta, 1/2 tsp harissa whisked into eggs. 2) Green garden: 30 g peas + 20 g spinach for pepper, 1/2 tsp lemon zest.",
    "Tips: 1) Medium-low heat + cold water = fluffy, never rubbery. 2) Remove while top still shines; it finishes on the plate. 3) Warm fridge-cold filling first, so it never cools the eggs.",
]


def assemble_recipe():
    """Join every chunk into the single entry text, no trailing newline."""
    chunks = [TITLE, META, PANTRY] + METHOD + EXTRAS
    return "\n".join(chunks)


def destination():
    """Where the entry goes: $OUTPUT_DIR/entry.txt, default /output."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return out_dir, os.path.join(out_dir, "entry.txt")


def check_output_dir(out_dir):
    """Refuse to run when the output directory cannot be written to.

    Exits 1 with a clear error instead of letting the write blow up
    with a traceback later.
    """
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        print(f"check failed: output dir {out_dir} is not a directory",
              file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"check failed: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        sys.exit(1)
    probe = os.path.join(out_dir, ".omelette-write-probe")
    try:
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("probe")
        os.remove(probe)
    except OSError as exc:
        print(f"check failed: output dir {out_dir} is not writable: {exc}",
              file=sys.stderr)
        sys.exit(1)


def main():
    out_dir, target = destination()
    check_output_dir(out_dir)
    text = assemble_recipe()
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(target, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("check failed: read-back mismatch in entry.txt",
              file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
