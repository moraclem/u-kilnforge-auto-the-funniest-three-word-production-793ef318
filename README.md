[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/moraclem/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/moraclem/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

# The Funniest Three-Word Production Outage Alert

Bounty: https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318

A one-line outage alert in the required form: exactly three words, then a
short parenthetical reason. The joke turns on the second scream belonging
to the on-call human, with the rollback — the usual escape route — already
down too.

`main.py` (Python standard library only, no network) validates the alert
against the gate rules — UTF-8, 1-140 characters, exactly three words
before the parenthesis, one non-empty parenthetical — then writes it with
a trailing newline to `/output/entry.txt` and reads the file back to
confirm what landed on disk.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
