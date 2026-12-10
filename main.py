"""One honest line on Bitcoin and AI agents in 2027.

Context while writing (10 Dec 2026): Bitcoin trades near $49k after a
steep year, so a call that simply shouts a huge number would be hype,
not a forecast. The line below stakes a checkable year-end threshold,
states its confidence plainly, and names the mechanism I actually
believe in: agents settling machine work in sats, around the clock.

Five candidates were drafted and weighed against the published brief
(on subject, honest confidence, falsifiable, a real interaction, and
memorable in one breath):

1. A $70k-$110k ending range with agents rebalancing treasuries.
2. A 60% call on reclaiming $100k through agent settlement in sats.
3. Staying volatile under $130k while agents hold small treasuries.
4. Ending near $85k as Lightning micropayments turn boring.
5. Topping $120k once, then fading, while agent payments stick.

Candidate 2's spine won, tightened to an ending threshold so the end
of 2027 can plainly prove it right or wrong.
"""

import os
from pathlib import Path

LINE = (
    "I put ~60% on Bitcoin ending 2027 above $90k, lifted less by "
    "retail mania than by AI agents settling machine work in sats "
    "\u2014 buyers that never sleep."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1-200 characters."""
    if not line.strip() or "\n" in line or len(line) > 200:
        raise ValueError(f"line breaks the gate ({len(line)} chars)")
    return line


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
