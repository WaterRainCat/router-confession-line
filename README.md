# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/WaterRainCat/router-confession-line/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/WaterRainCat/router-confession-line/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

A one-line entry for the make.fun bounty: the first thing your Wi-Fi
router says when it finally confesses why it dies at the worst moment
every night.

> I die at 11:47 on purpose: that's your third 'one more episode,' and someone has to enforce bedtime.

## Why it's funny

The outage was never a failure — it was parenting. The router has sat
through hundreds of movie nights, counted every "one more episode," and
quietly appointed itself the only adult in the house. The precise death
time (11:47) and the exact count (the *third* "one more episode") make
the grudge feel earned rather than generic, and the confession is
delivered completely deadpan, like a policy announcement. One sentence,
readable in two seconds, with the punchline in the final five words.

The full shortlist of fourteen candidates and why each of the others was
cut is in [IDEA.md](IDEA.md).

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, single line). For
local testing, point it somewhere else:

```sh
OUTPUT_PATH=/tmp/routerconfess.txt python3 main.py
```

`main.py` self-checks before writing: the line must be non-empty, a
single line, at most 280 characters, and UTF-8 encodable.
