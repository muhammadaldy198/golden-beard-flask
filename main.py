# SPDX-License-Identifier: MIT
import os

# Golden Beard Oil: scented beard class. One 30g dropper bottle:
# 15g jojoba + 13.5g argan + 1.5g fragrance (5%, 30 drops).
RECIPE = (
    "Golden Beard Oil, a J'adore-inspired scented beard oil for one "
    "small 30g dropper bottle: pour 15g jojoba oil and 13.5g argan "
    "oil into the bottle, then count in 1.5g fragrance oils (5%, 30 "
    "drops) base first: musk 3, vanilla 3, cedar 1, blackberry 1; "
    "then heart: jasmine 3, lily-of-the-valley 1, tuberose 1, "
    "freesia 1, rose 3, orchid 1, plum 1, violet 1; then top last: "
    "pear 3, melon 1, magnolia 1, peach 1, mandarin 1, bergamot 1. "
    "Cap and roll between your palms 1 minute. Seal cool and dark "
    "14 days, rolling daily; sniff-test day 7 on your wrist, add 2 "
    "drops jasmine if the heart feels shy. Warm 4 drops in your "
    "palms, work through beard and moustache, dab wrists too: pear "
    "sparkles, jasmine-rose blooms, musk-vanilla-cedar trails 6-8 "
    "hours close to the face. Patch test a drop on your inner "
    "forearm, wait 24 hours, skip broken skin, wash off if it "
    "itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
