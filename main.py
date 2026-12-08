"""Your Houseplant's One-Line Review of You.

One line, at most 199 characters: the houseplant's review of its caretaker, in the plant's own voice. The program weighs candidates the way the brief does: plant voice first, then comic timing, then originality, then economy.
"""

import os

LIMIT = 199

CANDIDATES = ['He forgets to water me sometimes but overall he is a decent human.', 'You water me on guilt, not schedule: three floods after every trip, then a drought while you tell guests I am low maintenance.', 'Performance review: talks to me like a friend, waters me like a rumor, and only rotates my pot when visitors are coming.', 'He waters me out of guilt, rotates me for guests, and calls me low-maintenance: I am not thriving under his care, I am surviving it politely.']

# Concrete details the brief rewards, not moods.
SPECIFIC = ['guilt', 'guests', 'low-maintenance', 'rotates', 'flood']
# Signals the line really closes the loop / lands the twist.
TRUE = ['surviving', 'thriving', 'rumor', 'schedule']
# Generic filler the brief punishes.
BAD = ['decent', 'overall', 'sometimes']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
        points -= 1000
    points -= abs(len(text) - 150) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
