"""One Perfect Dish: Soto Ayam Lamongan.

Writes one concrete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure standard library; deterministic output.
"""

import os
import sys

RECIPE = """Soto Ayam Lamongan

Serves 4. A golden turmeric chicken soup from Lamongan, East Java — fragrant, light, comforting.

Broth: 1 chicken (about 1.2 kg), 2 litres water, 3 stalks lemongrass (bruised), 4 kaffir lime leaves, 2 cm galangal, 5 cloves garlic, 6 shallots, 2 cm turmeric, 2 cm ginger, 1 tsp ground coriander, salt and white pepper. Simmer 35 minutes over medium heat until tender; lift out, shred the meat, and keep the broth simmering gently.

To serve: 100 g rice vermicelli (soaked 10 minutes in hot water), 100 g bean sprouts (blanched 30 seconds), 2 hard-boiled eggs (halved), the shredded chicken, spring onion and celery leaves.

Ladle hot broth over each bowl, then add a spoonful of koya — toasted shrimp-cracker powder ground with fried garlic — a squeeze of lime, and sambal to taste.

The broth smells of lemongrass and turmeric; the koya melts in, thickening it slightly and adding a savoury crunch. Slurp it hot — the lime brightens every spoonful."""

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
