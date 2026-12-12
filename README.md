# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/meteorkmj/session-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/meteorkmj/session-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

- Bounty: https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e
- Prize: $10 (1st $4 / 2nd $2.50 / 3rd $1.75 / 4th $1 / 5th $0.75, top 5 share)
- Deadline (Beijing): 2026-12-13 07:50
- Entry fee: $0 (free)
- Entry character limit: 199 (gate: 1–199 chars, UTF-8)
- Entry length: 158 chars — PASS
- Rules source: kit `competition.yaml` (bundle digest 2342e28d…);
  the real task is one line (<=199 chars) rewriting the 'your session has expired, please log in again' notice as funny and painful as possible, judged pairwise on comic timing first, then originality, economy of words, and the wince of lost work.

## Entry text

> Please log in again: your session expired an hour ago, but we waited until you hit Submit on the form you can't reconstruct to tell you — for your protection.

## Status

Submitted to make.fun with the user's confirmation; final signing done by the user.

## Local check

`main.py` writes the entry text to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints it. Run and verify:

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && wc -c /tmp/out/entry.txt
```

## Why this line

Every expired-session notice is really two messages: the polite one on
screen, and the truth that the system sat on the news. This line lets
the system confess the timing -- it knew an hour ago, watched you
rebuild a form you cannot reconstruct, and spoke only at Submit -- and
then hides behind the oldest excuse in software, "for your
protection". The pain lands last, where the gate wants it.
