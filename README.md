# Trading Bot 3 AM Status Line

[![make.fun · u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/ukyo9k/trading-bot-3am-dec15/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/ukyo9k/trading-bot-3am-dec15/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

Entry for the make.fun bounty [Funniest 3 AM Trading Bot Status Line](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205).

The entry line:

> 03:00 status: down 18%. I've named the position Gerald and can't sell him now — wake up and be the villain.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` validates that the line is a single line of 1–140 characters (no whitespace-only text, no leading/trailing padding, no control characters) and writes it exactly as-is — UTF-8, no trailing newline — to `/output/entry.txt`.
