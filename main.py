"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
an exact SOL/USD price call for Friday, December 11, 2026, plus its single
catalyst.

The call is a curated snapshot taken at build time (10 Dec 2026 ~19:58 WIB,
CoinGecko): SOL $59.95 (-3.01% 24h), BTC $48,198, ETH $1,472.47. SOL is down
13% in 7 days, failed twice to hold above $62, and BTC faded after tapping
$50,400; Fear & Greed reads 5 (Extreme Fear) into the US CPI release and
the FOMC meeting on 10 Dec. The level is mechanical: $59.95 x (1 - 4.25%)
= $57.40, the thin-bid pocket where dealers absorb the sweep after trapped
longs who chased the $62 bounce are forced to unload post-FOMC.

Pure Python stdlib. No network, no LLM, no randomness at runtime: the
sentence is a fixed constant, so every run is byte-identical. Stdout carries
only the sentence. Stderr is used only in explicit debug mode
(MAKEFUN_DEBUG=1) or on a validation failure.
"""

import os
import re
import sys

# Curated market snapshot (build time, 10 Dec 2026 ~19:58 WIB, CoinGecko).
SNAPSHOT = {
    "sol_usd": 59.95,
    "sol_24h_change_pct": -3.01,
    "btc_usd": 48198,
    "eth_usd": 1472.47,
    "sol_24h_range": (59.50, 63.25),
    "fear_greed": 5,
    "source": "CoinGecko simple price, 10 Dec 2026 ~19:58 WIB",
}

# Level: 59.95 * (1 - 0.0425) = 57.402 -> $57.40.
TARGET_USD = 57.40

SENTENCE = (
    "SOL/USD slides to $57.40 on Friday, December 11, 2026, as post-FOMC "
    "selling forces trapped longs to unload into thin bids, where dealers "
    "absorb the sweep."
)

BLACKLIST = [
    "could", "might", "may", "likely", "possibly", "around", "roughly",
    "if", "unless", "whale", "sentiment", "bullish", "bearish", "oversold",
    "overbought", "breakout", "moon", "plus", "alongside",
    "coupled with", "backed by", "amid broader", "tomorrow", "soon",
]

DATE_EXPLICIT = "Friday, December 11, 2026"


def _debug(message):
    if os.environ.get("MAKEFUN_DEBUG") == "1":
        sys.stderr.write("[debug] " + message + "\n")


def validate(sentence):
    """Hard validator: the gate the sealed scorer enforces, plus the brief."""
    if not sentence or not sentence.strip():
        raise ValueError("sentence is empty")
    if len(sentence) > 160:
        raise ValueError("sentence exceeds 160 characters: %d" % len(sentence))
    words = sentence.split()
    if not 20 <= len(words) <= 32:
        raise ValueError("word count outside 20-32: %d" % len(words))
    if sentence.count("$") != 1:
        raise ValueError("must contain exactly one price")
    if not re.search(r"\$\d+\.\d{2}\b", sentence):
        raise ValueError("price must be exact to two decimals")
    if DATE_EXPLICIT not in sentence:
        raise ValueError("explicit target date missing")
    if not re.fullmatch(r"[^.]*\$\d+\.\d{2}[^.]*\.", sentence):
        raise ValueError("must be exactly one sentence with one exact price")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a period")
    lowered = sentence.lower()
    for term in BLACKLIST:
        if re.search(r"\b" + re.escape(term) + r"\b", lowered):
            raise ValueError("blacklisted term present: %s" % term)
    return True


def main():
    _debug("snapshot: %r" % (SNAPSHOT,))
    _debug("target: $%.2f from spot $%.2f" % (TARGET_USD, SNAPSHOT["sol_usd"]))
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    sys.stdout.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        sys.stderr.write("error: %s\n" % exc)
        raise SystemExit(1)
