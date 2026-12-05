# Turn $25 Into More in 7 Days: One Line

[![make.fun · u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/molenove-ship-it/turn-25-into-more/rank.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/molenove-ship-it/turn-25-into-more/reward.svg)](https://make.fun/bounty/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One-line plan for turning $25 into more money within 7 days, entered in the
[make.fun competition](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
"Turn $25 Into More in 7 Days: One Line".

Referral: `h231977a`

## The entry

> Day 1: spend $25 on lemons, sugar, cups and ice ($0.50 a cup, 50 cups). Sell fresh lemonade at $2 a cup by a busy park Saturday, target $100 by Sunday; if foot traffic is slow, move to the youth soccer fields and drop to $1.50.

## How it works

`main.py` is deterministic: no input, no network, no randomness. It writes
the entry to `/output/entry.txt` and self-checks the competition gate
(UTF-8 text, 1–240 characters, a single line, not only whitespace) plus a
plan-content check (the stake, unit economics, target figure, first-day
start and fallback are all present).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
