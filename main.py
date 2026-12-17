import os

ENTRY = """MIDNIGHT PEANUT-CHILI NOODLES
1 hungry cook | 12 min | 1 pot + bowl
Salty-sweet, sour and fiery; no fresh shopping needed.

INGREDIENTS
120g spaghetti or any long noodle; 1 tsp salt
Sauce: 2 tbsp (32g) peanut butter, 1 tbsp soy sauce, 2 tsp rice vinegar or calamansi, 2 tsp sugar, 1 tsp chili flakes/crisp, 1 small garlic clove, grated
Crushed peanuts/sesame, if you have them

METHOD
1. Boil 1.2L water + salt. Cook pasta 1 min less than packet time (usually 8-9 min).
2. Meanwhile whisk sauce in your serving bowl. Thick and pasty is normal.
3. Reserve 180ml pasta water; drain pasta.
4. Whisk 80ml hot pasta water into sauce, a splash at a time, until it pours like double cream.
5. Add pasta; toss 30-45 sec until glossy. Too tight? Add pasta water 1 tbsp at a time. Top with peanuts/sesame; eat from the bowl.

PRO TIP
Never loosen it with oil (greasy). Hot pasta water re-emulsifies peanut butter so sauce clings, not pools.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
