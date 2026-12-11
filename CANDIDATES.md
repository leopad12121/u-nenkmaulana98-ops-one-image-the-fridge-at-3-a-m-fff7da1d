# Candidates — One Image: The Fridge at 3 A.M.

Judge brief: one frame, one joke readable in two seconds at thumbnail size;
a concrete story told by the food itself, not by labels; funny + specific
beats pretty + generic; no text-heavy poster, no collage/panels. The field
is crowded (~190 entries in the first ~17 minutes), with many pickle-poker
and leftovers-meeting entries, so those two shapes are excluded on purpose.

Scoring: Instant (thumbnail readability) / Specific (only this food, only
at 3 a.m.) / Funny / Distinct (vs. the crowded field), each /5.

| # | Gag | Instant | Specific | Funny | Distinct | Total |
|---|-----|---------|----------|-------|----------|-------|
| 1 | **Butter sunbathing under the fridge light**: a stick of butter reclines on a cracker deckchair directly under the glowing fridge bulb, wearing sunglasses, holding a tiny olive cocktail, blissfully starting to melt while an ice cube beside it looks alarmed. The one warm light in the cold box is its beach sun. | 5 | 5 | 5 | 5 | **20** |
| 2 | **Egg gym**: eggs in their carton at 3 a.m., one egg straining to bench-press a sausage barbell while two eggs spot it. Protein, literally working out. | 4 | 5 | 4 | 4 | **17** |
| 3 | **Soup spa**: vegetables soaking in a steaming soup pot like a hot tub, cucumber slices over their eyes, a carrot leaning back in bliss. | 4 | 4 | 4 | 4 | **16** |
| 4 | Celery high-diving into a bowl of hummus while carrot sticks watch from the rim. | 4 | 4 | 4 | 3 | 15 |
| 5 | A sausage asleep in a hot-dog-bun bed, tucked under a cheese-slice blanket, mustard bottle as bedside lamp. | 4 | 3 | 3 | 4 | 14 |
| 6 | Noir interrogation: one meatball under the fridge-light spotlight, silhouetted condiment bottles questioning it. | 3 | 4 | 4 | 4 | 15 |
| 7 | A strawberry doing stand-up comedy on a cheese wedge stage, milk carton audience. | 3 | 3 | 4 | 3 | 13 |
| 8 | Broccoli trees with cauliflower sheep grazing on the crisper shelf. | 3 | 2 | 2 | 3 | 10 |
| 9 | The last cake slice hiding behind the milk, pretending it was never touched. (Named in the brief itself — the field will be full of it.) | 4 | 3 | 3 | 1 | 11 |
| 10 | Pickles playing poker / leftovers holding a meeting. (Explicitly excluded: already saturated in this field.) | 4 | 2 | 3 | 0 | 9 |

## Generation plan

AI-generate the top three (#1 butter sunbathing, #2 egg gym, #3 soup spa),
pick the strongest at thumbnail size, then revise it once with a specific
fix before shipping. Final image must be a whole PNG, at most 1024x1024
and 1 MiB.

## Result

All three generated candidates landed cleanly. Winner: **#1 butter
sunbathing** — the bulb-as-sun is specific to a fridge at 3 a.m., the
blissful melting butter vs. panicking ice cube reads in two seconds, and
the yellow-on-dark-blue contrast survives thumbnail size. #2 egg gym was
also instantly readable but the joke is a generic gym scene transplanted;
#3 soup spa was pretty and cozy but the softest laugh.

Revision (once, specific): tighter square crop of the 1600×1600 original
(x 80–1480, y 0–1400), removing the dead dark shelf below and the side
margins so butter, ice cube, and bulb fill the frame; resized to
1024×1024. Final `fridge.png`: 1024×1024 PNG, 1,026,175 bytes (under the
1 MiB gate), sha256
`366dd75066471a08776539268b0a24f5c0caa66b53189ea4472a9e81e6bc8ef6`.
