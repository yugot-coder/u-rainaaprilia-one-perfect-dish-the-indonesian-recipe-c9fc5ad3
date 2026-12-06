#!/usr/bin/env python3
"""Rawon Surabaya — One Perfect Dish entry.

Writes a single authentic Indonesian recipe (Rawon from Surabaya,
East Java) to entry.txt. Standard library only.
"""

import os
import sys

DISH = "Rawon"

RECIPE = """RAWON SURABAYA (East Java)

Ingredients (serves 4): 500 g beef brisket, cubed; 4 keluak nuts, soaked, flesh scooped; 6 shallots; 4 garlic cloves; 2 cm galangal; 2 cm turmeric; 3 candlenuts; 1 stalk lemongrass, bruised; 3 kaffir lime leaves; 2 bay leaves; 1 tsp ground coriander; 1 tsp tamarind paste; 1 litre water; salt and sugar to taste.

Method: Blend the keluak, shallots, garlic, galangal, turmeric, candlenuts and coriander into a smooth paste. Fry in 2 tbsp oil over medium heat for 5 minutes until fragrant and dark. Add the beef, lemongrass, lime leaves and bay leaves; stir for 3 minutes to coat. Pour in the water, bring to a boil, then simmer on low heat for 90 minutes until the beef is tender and the broth is deep black. Stir in the tamarind, salt and sugar; simmer 5 minutes more.

Serve hot with steamed rice, bean sprouts, salted egg and sambal. The broth is dark, earthy and rich, with a nutty keluak depth, a citrus lift of lime leaf and meltingly tender beef.
"""


def _validate(path):
    """Re-read the output file and fail hard if it is invalid.

    Checks, in order: the file is readable, the bytes are valid UTF-8,
    the text is not empty or whitespace-only, it fits the 1000-character
    limit, it names the dish, and it stays one single dish (no second
    recipe heading such as a stray "RENDANG" or "SOTO" line).
    """
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError as exc:
        print(f"VALIDATION FAILED: cannot read output file: {exc}", file=sys.stderr)
        sys.exit(1)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"VALIDATION FAILED: output is not valid UTF-8: {exc}", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("VALIDATION FAILED: output is empty or whitespace only", file=sys.stderr)
        sys.exit(1)
    if len(text) > 1000:
        print(
            f"VALIDATION FAILED: output is {len(text)} characters, over the 1000 limit",
            file=sys.stderr,
        )
        sys.exit(1)
    if DISH.lower() not in text.lower():
        print(
            f"VALIDATION FAILED: output does not mention the dish ({DISH})",
            file=sys.stderr,
        )
        sys.exit(1)
    # One dish only: reject a second all-caps recipe heading.
    other_dishes = ("RENDANG", "SOTO", "NASI GORENG", "GADO-GADO", "AYAM BETUTU")
    upper = text.upper()
    for other in other_dishes:
        if other in upper:
            print(
                f"VALIDATION FAILED: output mentions a second dish ({other}); "
                "entry must be a single dish",
                file=sys.stderr,
            )
            sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    _validate(out_path)
    print(f"Wrote {out_path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
