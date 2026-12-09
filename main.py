#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry writer.

Writes the single sharpest call on ETH for the next trading day
(Dec 10, 2026) to entry.txt. Fully deterministic: no network,
no randomness, no clock.
"""
import os

# The call, chosen from three candidates in CANDIDATES.md.
# Live ETH at build: $1,435.76 (CoinGecko, 9 Dec 2026 07:49 WIB).
# FOMC decision Wed Dec 9 19:00 UTC (= Dec 10 02:00 WIB); a 25bp hike is
# ~97% priced in (Polymarket 97.4%), so the hike itself cannot surprise —
# the swing factor is the 2027 dot plot and Chair Warsh's guidance.
# The field clusters bearish ($1,372-$1,385); this call takes the other
# side of that crowded trade: a dovish tilt after a fully-priced hike
# triggers relief plus short-covering.
CALL = (
    "ETH reclaims $1,510 on Dec 10 as the fully-priced 25bp FOMC hike "
    "lands with a dovish dot plot and shorts cover; invalidated by a "
    "close below $1,415."
)


def pick_output_dir():
    """Return the first writable output directory, in priority order."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("probe")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return None


def main():
    out_dir = pick_output_dir()
    if out_dir is None:
        raise SystemExit("no writable output directory found")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL + "\n")
    print("wrote %s (%d chars)" % (path, len(CALL)))


if __name__ == "__main__":
    main()
