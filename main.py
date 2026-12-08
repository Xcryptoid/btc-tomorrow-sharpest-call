#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one BTC price call for tomorrow (9 Dec 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default ./output/entry.txt).

The call is a fixed text, composed from market facts verified on the
morning of 8 Dec 2026: BTC near $47,500-48,000 after rebounding ~7% from
its Saturday low near $40,833; US spot BTC ETFs saw ~$1.8bn net outflows
last week; the FOMC decision lands tomorrow (9 Dec) at 2pm ET with a 25bp
hike ~95% priced in, dot plot and Chair Warsh's press conference the same
afternoon.

Stdlib only, no network, no file reads outside this repository.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin reclaims $50,000 tomorrow, pushing through the $48,767 "
    "December 7 high, when the FOMC delivers its fully priced 25bp hike "
    "and Warsh's press conference signals the tightening cycle is over, "
    "pulling ETF buyers back after last week's $1.8bn outflow. "
    "A daily close below $47,200 kills the call."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Revision notes (8 Dec 2026, after the first test run):
# - Invalidation is the 7 Dec close ($47,200), not the 7 Dec low ($45,850):
#   losing the close level means the rebound thesis has failed, while the
#   low is a wider stop that would let a dead call linger.
# - The target path runs through the 7 Dec high ($48,767) first, so the
#   judge can check the call's progress intraday, not only at $50,000.
# - The catalyst is deliberately the FOMC's tone (dot plot + Warsh presser),
#   not the hike itself, because the 25bp hike is ~95% priced in: a priced
#   event cannot be the surprise that moves BTC in the next 24 hours.
# - ETF flow is the mechanism, not a second call: last week's ~$1.8bn
#   outflow is the sidelined money that returns if the cycle is judged over.
