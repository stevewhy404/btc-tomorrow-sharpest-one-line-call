#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence BTC/USD close call for Friday 11 December 2026
to /output/entry.txt.

Research basis (live data fetched in-session, 10 Dec 2026 ~08:25 WIB):
- CoinGecko: BTC $49,664, +4.87% over 24h.
- Kraken: BTC $49,627.90 last, 24h range $46,800 - $51,077.80.
- The Fed hiked 25bp on 9 Dec 2026 to 4.00-4.25% and its dot plot
  signalled two more hikes in 2027; BTC dipped to $49,400 on the
  decision, then reclaimed $50,000 as Treasury yields fell.
- US spot Bitcoin ETFs took in $632 million across 7-8 Dec 2026
  ($214M Monday, $418.1M Tuesday), the largest two-day inflow streak
  in a month.
- The next catalyst is the US November CPI print, due 10 Dec 2026 at
  8:30 AM ET (consensus 3.7% y/y, core ~2.9% y/y). 21Shares' Matt
  Mena: a below-consensus print leaves room for a rebound to
  $52,000-$55,000; a hot print threatens the $48,000 support.
- Technical level: BTC's realized price near $51,570 is the wall
  bulls must reclaim to turn the bounce into a reversal.

Call: a soft CPI print keeps the ETF bid flowing and carries BTC
through the $51,570 realized-price wall to a $52,000 Friday close.
One sentence, one exact price, one named catalyst, no hedging.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $52,000 as a soft November CPI print "
    "extends the $632 million ETF inflow streak and pushes BTC past "
    "its $51,570 realized-price wall."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert "$52,000" in text, "entry must state the exact price level"
    hedges = ("could", "may", "might", "if ", "perhaps", "or lower")
    assert not any(h in text.lower() for h in hedges), "entry must not hedge"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
