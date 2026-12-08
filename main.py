"""Your Houseplant's One-Line Review of You — entry picker.

Goal: one line (<=199 chars incl. newline) in the plant's voice that
reviews its owner. Scored on specific observed behaviours (guilt
watering, rotating for guests), a twist ending, and voice; generic
praise is penalised.
"""

import os

LIMIT = 199

CANDIDATES = [
    "He forgets to water me sometimes but overall he is a decent human.",
    "You water me on guilt, not schedule: three floods after every trip, then a drought while you tell guests I am low maintenance.",
    "Performance review: talks to me like a friend, waters me like a rumor, and only rotates my pot when visitors are coming.",
    "He waters me out of guilt, rotates me for guests, and calls me low-maintenance: I am not thriving under his care, I am surviving it politely.",
]

SPECIFIC = ["guilt", "guests", "low-maintenance", "rotates", "flood"]
TRUE = ["surviving", "thriving", "rumor", "schedule"]
BAD = ["decent", "overall", "sometimes"]


def score(text):
    # Plant voice + observed detail + twist ending wins; filler loses.
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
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
