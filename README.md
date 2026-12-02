# One Pack, One Seriously Upgraded Bowl

[![make.fun · u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Biose-dot/one-pack-upgraded-20261201/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Biose-dot/one-pack-upgraded-20261201/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

One complete recipe upgrading a single pack of instant noodles — exact
amounts, timed steps, two variations and three tips — judged on how
delicious the bowl sounds, how inventive the upgrade is, and how easily a
beginner could cook it.

**Entry (963 characters): Peanut-Lime Chicken Ramen**

> PEANUT-LIME CHICKEN RAMEN — one pack, upgraded. Broth boost: 1 tbsp smooth peanut butter, juice of 1/2 lime, 1 tsp sriracha, stirred into the seasoning. Protein: 1 egg + 50 g shredded rotisserie chicken. Veg: 1 small carrot, julienned, + 2 spring onions, sliced. Topping: 10 crushed salted peanuts + a pinch of coriander leaves. 1. Boil 400 ml water; add noodles, cook 2 min on high. 2. Stir in seasoning, peanut butter, sriracha and half the lime juice; simmer 1 min on medium. 3. Crack in the egg, cover, 2 min on low until the white sets. 4. Off the heat, add chicken, carrot and spring onions; rest 1 min. 5. Top with peanuts, coriander and the rest of the lime. Variations: swap chicken for 60 g firm tofu, cubed; swap sriracha for 1 tsp chilli crisp. Tips: 1. Whisk the peanut butter into a ladle of hot broth first — no clumps. 2. Keep the egg off a rolling boil or the yolk turns chalky. 3. Eat at once: noodles drink broth fast and go soggy in 5 minutes.

Why this recipe: it was the winner of an 8-candidate internal tournament,
judged pairwise on the published judge brief. Peanut butter melting into
ramen broth is a fresh idea beyond the usual cheese slice and soy sauce;
lime gives acid, sriracha gives heat, peanut gives richness, and the
crushed-peanut topping gives crunch — layered so the noodles still taste
of themselves. Every amount is exact, every step is timed with a heat
level, and the tips solve real beginner traps (clumping peanut butter, a
chalky yolk, soggy noodles).

## How it runs

`main.py` writes the recipe to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`). It self-checks the gate: 1–1000
characters, not only whitespace, and that all six required sections
(broth boost, protein, veg, topping, variations, tips) are present.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4

## License

MIT — see [LICENSE](LICENSE).
