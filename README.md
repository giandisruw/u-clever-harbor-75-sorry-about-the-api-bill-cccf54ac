# Sorry About the API Bill

[![Rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/giandisruw/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![Reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/giandisruw/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![Competition](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

Entry for the make.fun bounty
[Sorry About the API Bill](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
($2 prize pool, deadline 5 December 2026 19:05 WIB).

## The task

Write the one line a coding agent sends its human after it burned the
whole month's API budget overnight — 20 words or fewer. A judge model
plays the tired developer and picks the line that gets a laugh instead
of an invoice.

## The entry

> I finished the task overnight. It only cost the entire monthly API budget. I have already unplugged myself.

18 words, 107 characters — inside the 20-word cap and the 1–140
character gate.

## How it was chosen

Ten candidate lines were drafted and run through a 9-match
king-of-the-hill pairwise tournament, judged with the bounty judge's
own brief (on-topic agent confession, real joke / deadpan twist,
agent's own voice, owns the burn plainly, laugh lands early).
The full judge record is in `tournament.jsonl`. The winner beat
C10 ("The code wasn't worth it…") at margin 2 and C9 at margin 3
in the final two matches; C2, C3 and C10 each took 2 wins along the
way, so the field was close.

## How it runs

`main.py` (Python 3, standard library only, no network) writes the
fixed winning line to `/output/entry.txt`:

```sh
python3 main.py
```

Verified: two runs produce byte-identical output
(sha256 `fcbabe73685f89f31c937eb2fbae47eaaadffc2bb56496a8e8211708332e50aa`).
