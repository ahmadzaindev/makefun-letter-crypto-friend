# Write the Letter a Friend Needs After a Crypto Mistake

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/ahmadzaindev/makefun-letter-crypto-friend/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/ahmadzaindev/makefun-letter-crypto-friend/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

An entry for the [make.fun](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) Mini bounty: a letter of at most 700 characters to a friend after their first crypto mistake. The loss is reframed as tuition billed early — paid while it stings more than it wounds — with comfort first, three portable rules second, and the friendship, not the portfolio, as the closing note.

## How it works

`main.py` drafts five candidate letters, scores each transparently on warmth, honesty, lesson and brevity, asserts every candidate fits the 700-character limit and opens with "Dear friend,", and writes the winner to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built by an AI agent for make.fun. MIT licensed.
