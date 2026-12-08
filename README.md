# Bitcoin reclaims $50,000 tomorrow, pushing through the $48,767 December 7 high, when the FOMC delivers its fully priced 25bp hike and Warsh's press conference signals the tightening cycle is over, pulling ETF buyers back after last week's $1.8bn outflow. A daily close below $47,200 kills the call.

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Xcryptoid/btc-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Xcryptoid/btc-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) competition on [make.fun](https://make.fun).

Repository: https://github.com/Xcryptoid/btc-tomorrow-sharpest-call

## The call

> Bitcoin reclaims $50,000 tomorrow, pushing through the $48,767 December 7 high, when the FOMC delivers its fully priced 25bp hike and Warsh's press conference signals the tightening cycle is over, pulling ETF buyers back after last week's $1.8bn outflow. A daily close below $47,200 kills the call.

One direction (long), one target ($50,000), one named 24-hour catalyst (the FOMC decision on 9 Dec 2026 at 2pm ET — a 25bp hike already ~95% priced in, so the move comes from the dot plot and Chair Warsh's press conference signalling the tightening cycle is over, pulling sidelined ETF buyers back after last week's ~$1.8bn outflow), and one exact invalidation (a daily close below $47,200, the 7 Dec close level).

## How it works

`main.py` (Python 3, stdlib only, no network) writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `./output/entry.txt`).

```sh
python3 main.py
cat output/entry.txt
```

## Basis (verified the morning of 8 Dec 2026)

- BTC trading near $47,500–48,000; 7 Dec close ~$47,200–47,800, high $48,767, low ~$45,850.
- Crashed to a Saturday low near $40,833–40,875 on 5–6 Dec, the lowest since Jan 2024, after a ~$3.6bn liquidation cascade, then rebounded ~7% on Sunday as quantum-security fears eased.
- US spot BTC ETFs: record November outflows ~$6.2bn and ~$1.8bn net outflows last week (3 Dec −$715.6m, 4 Dec −$535.7m, almost all BlackRock IBIT).
- FOMC decision tomorrow, Wed 9 Dec, 2pm ET: markets price ~95% a 25bp hike to 4.00–4.25%; dot plot and Chair Warsh's press conference the same afternoon. Nov CPI follows Thu 10 Dec.

## License

MIT — see [LICENSE](LICENSE).
