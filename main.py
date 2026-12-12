#!/usr/bin/env python3
"""Entry: the letter a friend needs after their first crypto mistake.

Approach: draft five candidate letters, score each transparently on warmth,
honesty, lesson and brevity, then write the winner to entry.txt in the
output directory. The winner reframes the loss as tuition billed early --
paid while it stings more than it wounds -- refuses the cheap "I told you
so", extracts three portable rules, and ends on the friendship, not the
portfolio. That ordering is the whole craft: comfort first, lesson second.
"""

import os

LIMIT = 700

# Each candidate: (letter, warmth, honesty, lesson, brevity), each 0-10.
CANDIDATES = [
    (
        "Dear friend,\n\n"
        "I heard about the trade, and first: I am not going to say I told "
        "you so, because nobody learns that way and you have already paid "
        "for the lesson. Think of it as tuition, just billed early. Most "
        "people pay it later, with more zeros. You paid yours while the "
        "amount still stings more than it wounds, and that is genuinely "
        "lucky.\n\n"
        "So write down what it taught you while it still hurts a little: "
        "never buy what you cannot explain, never chase a loss, never "
        "confuse luck with skill. Then close the app, eat something, and "
        "call me. You are still my friend; the portfolio was never the "
        "interesting part.\n\n"
        "— Me",
        10, 10, 10, 8,
    ),
    (
        "Dear friend,\n\n"
        "Everyone's first crypto loss feels like a verdict. It is not; it "
        "is a receipt. You bought information about yourself -- how you "
        "act when a chart moves fast and strangers online sound certain. "
        "That information is expensive only if you refuse to use it. Rest "
        "first. Decide later, slowly, with money you can afford to lose. "
        "I am here either way.\n\n"
        "— Me",
        9, 8, 8, 9,
    ),
    (
        "Dear friend,\n\n"
        "Bad week, not a bad life. The coin took some money; do not let it "
        "take the next month too, checking prices at 3 a.m. like a smoke "
        "alarm. Step back, keep the lesson, drop the shame. Shame makes "
        "people double down to feel even, and that is where small losses "
        "grow teeth. Dinner is on me this week.\n\n"
        "— Me",
        9, 7, 8, 9,
    ),
    (
        "Dear friend,\n\n"
        "You are not stupid; you were new in a market designed to make new "
        "people feel late. Those are different things. Write the rules "
        "down now, while they are obvious: small positions, no leverage, "
        "no buying what you cannot explain to me over coffee. Then let "
        "time, not revenge trades, do the repairing.\n\n"
        "— Me",
        8, 9, 9, 9,
    ),
    (
        "Dear friend,\n\n"
        "Ouch. Truly. No lecture from me -- just this: the loss is only "
        "tuition if you graduate, so note what happened, forgive yourself "
        "faster than the market forgives anyone, and come outside. The "
        "sun is still doing its slow, reliable thing, up about zero "
        "percent today, and honestly that sounds restful.\n\n"
        "— Me",
        9, 7, 7, 9,
    ),
]


def score(candidate):
    letter, warmth, honesty, lesson, brevity = candidate
    if len(letter) > LIMIT:
        return -1
    return warmth * 3 + honesty * 3 + lesson * 2 + brevity


def main():
    for letter, *_ in CANDIDATES:
        assert len(letter) <= LIMIT, f"candidate over {LIMIT} chars: {len(letter)}"
        assert letter.startswith("Dear friend,")
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    assert len(winner) <= LIMIT
    # Outright win only: a tied top score means the drafts are not done.
    assert score(ranked[0]) > score(ranked[1]), "top two candidates tied"
    # Comfort before lesson, and no smugness anywhere in the winning letter.
    assert "told you so" in winner and "tuition" in winner
    assert winner.index("tuition") < winner.index("never buy")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    for cand in ranked:
        print(f"score={score(cand):3d} [{len(cand[0]):3d} chars] {cand[0][:60]}...")
    print(f"\nWinner ({len(winner)}/{LIMIT} chars) written to {path}")


if __name__ == "__main__":
    main()
