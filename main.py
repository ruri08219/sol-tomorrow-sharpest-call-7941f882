#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes the price call to /output/entry.txt (UTF-8, 1-300 chars).
Stdlib only. No network: the call was grounded in live market data
(Hyperliquid + CoinGecko, 4 Dec 2026 ~16:40 WIB) at build time.
"""

import os
import tempfile

ENTRY = (
    "SOL $69.50 at 21:00 WIB 5 Dec. SOL held the $63.20 low and is basing "
    "at $67 while BTC bleeds -6.4% \u2014 relative strength plus a bounce off "
    "the low points to a push to the $69.76 24h high. Wrong if $63.20 "
    "breaks: then $60 opens fast."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 300, "entry must be 1-300 chars"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    fd, tmp_path = tempfile.mkstemp(dir=OUT_DIR, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print("wrote %s (%d chars)" % (OUT_PATH, len(ENTRY)))


if __name__ == "__main__":
    main()
