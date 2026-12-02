"""One Pack, One Seriously Upgraded Bowl — tournament winner (recipe B).

Candidate tournament: 8 complete recipes (A–H), each 1–1000 chars with exact
amounts for broth boost / protein / vegetables / egg / toppings, timed steps
with heat, 2 variations and 3 tips. Pairwise elimination on the judge brief,
criteria in order: (1) genuine single-pack upgrade, exact amounts + times;
(2) delicious — savoury depth, acid, heat, richness, noodles still tasting
of themselves; (3) inventive beyond cheese slice + soy sauce; (4) beginner
could cook it; (5) concrete variations + tips, rich/balanced/not soggy.

Bracket: B beat A (peanut+lime layers all four flavours; miso-butter corn is
a known classic), C beat D (tomato-egg-parmesan more surprising than
gochujang-kimchi, a standard pairing), E beat F (carbonara ramen is a known
viral format and lacks acid), H beat G (black-garlic oil is specific and
fresh; tuna-mayo is conbini-standard). Semis: B beat C (heat + acid +
richness + crunch, heartier protein), E beat H (fuller bowl). Final: B beat
E — peanut butter melting into ramen broth is the single most surprising
concrete image, the lime-acid finish is vivid, and coconut-lemongrass is a
familiar Thai-soup move. Winner: PEANUT-LIME CHICKEN RAMEN, 963 chars.
"""

import os

ENTRY = (
    "PEANUT-LIME CHICKEN RAMEN \u2014 one pack, upgraded. Broth boost: 1 tbsp "
    "smooth peanut butter, juice of 1/2 lime, 1 tsp sriracha, stirred into the "
    "seasoning. Protein: 1 egg + 50 g shredded rotisserie chicken. Veg: 1 small "
    "carrot, julienned, + 2 spring onions, sliced. Topping: 10 crushed salted "
    "peanuts + a pinch of coriander leaves. 1. Boil 400 ml water; add noodles, "
    "cook 2 min on high. 2. Stir in seasoning, peanut butter, sriracha and half "
    "the lime juice; simmer 1 min on medium. 3. Crack in the egg, cover, 2 min "
    "on low until the white sets. 4. Off the heat, add chicken, carrot and "
    "spring onions; rest 1 min. 5. Top with peanuts, coriander and the rest of "
    "the lime. Variations: swap chicken for 60 g firm tofu, cubed; swap "
    "sriracha for 1 tsp chilli crisp. Tips: 1. Whisk the peanut butter into a "
    "ladle of hot broth first \u2014 no clumps. 2. Keep the egg off a rolling boil "
    "or the yolk turns chalky. 3. Eat at once: noodles drink broth fast and go "
    "soggy in 5 minutes."
)


def main():
    # Gate mirror: entry must be 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), "entry violates gate"
    # Judge-brief mirror: the recipe must carry its variations and tips,
    # and name all five parts (broth boost, protein, veg, egg, topping).
    for section in ("Broth boost:", "Protein:", "Veg:", "Topping:",
                    "Variations:", "Tips:"):
        assert section in ENTRY, f"entry missing {section}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
