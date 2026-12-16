"""Save the Oversalted Soup - one rescue plan, at most 120 words / 780 chars.

Internal tournament (14 candidates, judged on: really cuts salt in a full
pot / doable in 20 minutes under stress / wastes least):
 1 potato absorbs salt        - weak myth, slow; out
 2 discard half, add water    - works but wastes half the pot; out
 3 water into the full pot    - overflows, thin; out
 4 cream/milk only            - masks, salt stays; out
 5 sugar + lemon only         - perception only, far too little; out
 6 split pot, freeze half, refill the rest unsalted
                              - halves salt per spoonful, zero waste; CORE
 7 rice/pasta to soak it up   - volume balloons, tight on time; reserve
 8 dry lentils                - may not soften in time; out
 9 canned tomato + frozen veg - unsalted bulk rebuilds body; MERGE
10 serve over plain starch    - dilutes every mouthful; FINAL SAFETY NET
11 strain, rinse, fresh broth - flavour and broth wasted; out
12 vinegar/fat/herbs only     - perception only; out
13 ice cubes                  - slow, watery; out
14 cook a second unsalted pot - no time, double volume; out
Winner: 6 + 9 + 10, finished with acid, fat, a pinch of sugar and a
measured taste-and-adjust loop. Hot water, not stock: stock is salty.

Revision log:
 v1 first full draft of the winning plan (961 chars: over the gate).
 v2 hard compression: numerals, tsp/tbsp, filler cut, amounts kept.
 v3 spend the freed characters on credibility: no-salt tomatoes, lid on
    (boiling down concentrates salt), serve over unsalted rice or plain
    bread, full plain-English units.
 v4 longer, more precise words (container, boiling water, covered)
    overshot to 124 words; v5 cuts four short words and lengthens key
    ones (unsalted refilling, thickness, freezer container) to land
    at 120 words with the same content.
"""

PLAN = (
    "1. Minutes 0-2: boil a kettle. Ladle half the soup "
    "(approximately 6 cups) into a freezer container; freeze as a "
    "salty base. Nothing wasted.\n"
    "2. Minutes 2-4: add 4 cups boiling water (not stock: salty), one "
    "400-gram can no-salt tomatoes, 2 cups frozen peas.\n"
    "3. Simmer 8 minutes covered (boiling down concentrates salt). "
    "Mash a ladleful of vegetables against the side; stir back for "
    "thickness.\n"
    "4. Add 2 teaspoons lemon juice or vinegar, 1 tablespoon oil or "
    "butter, 1/2 teaspoon sugar if sharp. Taste: salty? Add 1 cup "
    "boiling water; simmer 2 minutes; taste.\n"
    "5. Serve by minute 18 over unsalted rice or with plain bread.\n"
    "Why it works: unsalted refilling halves salt per mouthful; "
    "tomato, acid, fat restore flavour."
)


def main() -> None:
    assert 1 <= len(PLAN) <= 780, len(PLAN)
    assert len(PLAN.split()) <= 120, len(PLAN.split())
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(PLAN)
    except OSError:
        pass
    print(PLAN)


if __name__ == "__main__":
    main()
