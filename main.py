#!/usr/bin/env python3
"""Solana 24-hour low call.

Writes one line to /output/entry.txt: the single lowest SOL price in USD
expected over the next 24 hours, plus a short reason.

The call below was fixed at build time from verified market data pulled
2026-12-09 ~01:45 UTC (CoinGecko hourly candles + Coinbase spot, agreeing
at about $59.80):

  * SOL spot: ~$59.76-59.81, pinned under $60 after two rejections there.
  * Last 24h range: low $58.76, high $60.69 -- a tight, heavy band.
  * Last six hourly closes: $59.89, $59.86, $59.99, $59.69, $59.81, $59.76 --
    flat, no bounce, sellers in control under the round number.

Read: the $60 ceiling has held twice, momentum is flat-to-soft, and the
$58.76 low is the only nearby floor. A retest of that low breaks it, and
the next resting bids cluster near $57.40, so that is where the 24-hour
low prints. One number, no hedge, no range.

The program is fully deterministic: no network, no clock, no randomness.
Running it twice produces byte-identical output.
"""

import os

# Key levels from the verified 24h data: $58.76 is the nearby floor (the
# low of the last 24 hours, the only support under spot), and $60.00 is
# the ceiling that rejected price twice. A break of the floor opens the
# way down to the next resting bids near the $57.40 call.
SUPPORT_5876 = 58.76
RESISTANCE_6000 = 60.00

# The call: one exact price, one concrete reason.
PRICE_USD = "57.40"
REASON = (
    "rejected twice at ${res:g}, the ${sup:.2f} low gets retested and breaks"
    .format(res=RESISTANCE_6000, sup=SUPPORT_5876)
)

ENTRY_LINE = (
    "SOL's lowest price in the next 24 hours: ${price} \u2014 {reason}."
    .format(price=PRICE_USD, reason=REASON)
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
