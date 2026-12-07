import os

TEXT = (
    "BTC at $47,184 on 7 Dec is in capitulation, not a calm downtrend: it closed "
    "$45,500 on 4 Dec, fell to $40,833 on 5 Dec, then rebounded to $47,201 on 6 Dec. "
    "US spot ETFs lost $535.7M on 4 Dec and $1.799B over 30 Nov-4 Dec, while 14-day "
    "RSI hit 12.6, the lowest since Nov 2018. That forced selling looks exhausted, and three "
    "wallets withdrew 3,500 BTC from BitGo on 6 Dec. Standard Chartered still targets "
    "$60,000 at year-end after cutting its forecast. Supply adds only about 450 BTC/day "
    "(3.125 per block; 20.12M of 21M mined). I assume ETF outflows slow and no new macro "
    "shock hits. Wrong if ETFs keep losing over $500M/day, BTC closes below $40,833, or "
    "liquidity deteriorates sharply. Christmas Day 2026 call: $52,000 "
    "(range $48,000-$56,000), 55% confidence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
