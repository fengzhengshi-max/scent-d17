import os

ENTRY = """Velvet Vanilla-Coffee Room Scent

Mix: 100 g jasmine rice, 40 g whole coffee beans, 2 tbsp vanilla sugar, 1 tsp cocoa, 1 tsp brown sugar, 1/2 cinnamon stick, 3 cardamom pods, 2 dried orange-peel strips (5 cm).

1. Lightly crack beans and cardamom; crumble cinnamon. Whole, not ground, beans stay mellow.
2. Warm all in a dry pan, lowest heat, 3-4 minutes, stirring, until fragrant and rice is pale gold; never let it smoke.
3. Cool 10 minutes; tip into a shallow bowl. Toasted rice releases scent slowly. Stir daily; re-warm 2 minutes every 3 days; replace after 2 weeks.

Room scent only: never on skin or eaten; keep from children, pets and heat. No flammable solvents.

Silky vanilla folds into cafe-creme coffee and dark cocoa, with toasted warmth and an orange lift, so nothing turns heavy.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
