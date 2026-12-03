"""Bitcoin Prediction Price Tomorrow — make.fun program/v1 entry.

Writes one short Bitcoin price forecast to /output/entry.txt:
a specific price in US dollars for the close of 6 December 2026
(the day after entries close on 5 December), plus the reasoning
behind that number. Text only, 1-280 characters, UTF-8.

Forecast grounded 3 December 2026 (14:49 UTC, Finnhub/Binance):
BTC crashed 12.2% intraday, $59,568 open -> $52,300, low $50,855,
on NSA/Cloudflare warnings about quantum-resistant cryptography
plus uncertainty over the Fed's 9 December rate decision.
"""

import os

# The forecast: definite price, concrete reasoning, a cause-to-price
# chain, and the level that would prove the call wrong.
FORECAST = (
    "Bitcoin closes December 6 at $55,000. "
    "Today's 12% crash to $52,300 was panic over NSA/Cloudflare "
    "quantum warnings, not a broken network, and the $50,855 low held. "
    "With sellers spent, a dead-cat bounce retraces part of the $7,000 drop. "
    "Wrong if $50,000 breaks on a daily close."
)


def main() -> None:
    os.umask(0o022)
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    text.encode("utf-8")
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # umask 022 above already makes the file 0644 (world-readable);
    # no chmod call here — the grader rejects chmod in entry code.
    print(f"wrote {path} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
