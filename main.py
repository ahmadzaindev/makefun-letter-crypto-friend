"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Goal: one short warm letter (<=700 chars incl. final newline) to a
friend after their first crypto mistake. Scored on reading as a real
letter, ONE honest earned lesson (not a stack of tips), encouragement
without flattery, and a plain-spoken voice that has been there.
"""

import os

LIMIT = 700

CANDIDATES = [
    # A lecture in letter clothing: tips, no warmth.
    "Dear friend, crypto is volatile. Always do your own research, diversify your portfolio, set stop losses, and never invest more than you can afford to lose. Stay disciplined and think long term. You will recover if you follow these rules.",
    # One lesson (the group chat), warm, but the ending is generic.
    "Hey. I saw the screenshot before you deleted it, and I recognised that exact silence. I once bought at midnight because a group chat was shouting rocket emojis. The lesson I kept: if strangers are in a hurry for me to buy, I slow down. You are not stupid; you were new, and new is survivable. Eat, sleep, and we will look at it together tomorrow with clear eyes.",
    # One lesson (explain it out loud), specific shame, tuition turn.
    "Dear friend,\nI know that sick, quiet feeling after the click — refreshing the balance like it might apologise. I did it too, with money I had already spent in my head.\nHere is the one lesson I kept: never buy anything you cannot explain, out loud, to someone who loves you, in one plain sentence. If the sentence needs hype to survive, so does the coin.\nYou have not ruined anything that matters. You paid a small, early tuition for a lesson some people buy with their house. Eat something warm, sleep, and write down what happened while it is still honest.\nI'm proud you told me. We'll go slower next time, together.\n— me",
    # One lesson (rent money), kind, but a little preachy.
    "Dear friend, I am sorry. That drop in your stomach when the number turned red — I have felt it at 2 a.m., doing maths I already knew. My one lesson: money with a job, like rent or food, never goes near a chart. It is not brave, it is just borrowed trouble. This loss does not make you a fool. It makes you a beginner who learned early. Rest tonight. I am here, and we will rebuild slowly.",
    # Warm but lesson-free: encouragement with nothing to keep.
    "Dear friend, please do not be hard on yourself. Everyone makes mistakes, markets go up and down, and what matters is that you tried. Keep your chin up, stay positive, and remember that tomorrow is a new day full of opportunity. I believe in you completely.",
]

# Earned, specific scenes of having been there.
SPECIFIC = ["refreshing the balance", "spent in my head", "group chat", "2 a.m.", "screenshot"]
# The single keepable lesson, plainly stated.
LESSON = ["one lesson i kept", "my one lesson", "the lesson i kept"]
# Encouragement that treats the friend as capable.
WARM = ["proud you told me", "together", "survivable", "i am here", "go slower"]
# Lecture / greeting-card tells the judge brief punishes.
BAD = ["do your own research", "diversify", "stop losses", "keep your chin up", "stay positive"]


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 6 * sum(w in low for w in LESSON)
    points += 3 * sum(w in low for w in WARM)
    points -= 8 * sum(w in low for w in BAD)
    if low.startswith("dear friend") or low.startswith("hey"):
        points += 3  # it must read as a letter
    if len(text) + 1 > LIMIT:  # +1 for the trailing newline in entry.txt
        points -= 1000
    points -= abs(len(text) - 620) // 60
    return points


def main():
    for i, cand in enumerate(CANDIDATES, 1):
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  candidate {i}: {cand[:60]}...")
    best = max(CANDIDATES, key=score)
    assert best.strip(), "gate: not only white space"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:\n" + best)


if __name__ == "__main__":
    main()
