"""After-Supper Mahogany Teakwood Kitchen Candle: original inspired-by card.

Writes the judged recipe text to /output/entry.txt when the grader's
output directory exists, otherwise to ./entry.txt for local checks.
The text is fixed, so every run produces byte-identical output.
"""

import os

ENTRY = """After-Supper Mahogany Teakwood Kitchen Candle (original inspired-by)
Makes one 200g candle in a 250ml, 72mm heatproof jar, for clearing supper smells.
Weigh (0.1g scale): 184g soy-coconut container wax; 16g fragrance oils, 8.7% of wax: 6.5g rich mahogany, 5g black teakwood, 3g dark oak, 1.5g frosted lavender. One CD-12 cotton wick matched to the 72mm jar, stuck dead-centre, clipped straight.
1. Warm jar. Melt wax in a bain-marie to 78°C/172°F, thermometer in wax, never direct heat.
2. Off heat at 72°C/162°F, add pre-blended oils; stir 2 minutes. Woods lead, oak dries them, lavender is a cool lift, never soap.
3. At 62°C/144°F pour slowly down the wall to 15mm headspace, holding 15g back. Tap out bubbles, re-centre wick.
4. After 3 hours melt the reserve, top up any sinkhole. Set 24 hours, lid once firm, cure 14 days.
First burn 3 hours to a full melt pool. Safety: trim wick to 5mm before every burn, 4 hours maximum, stop at 12mm wax left, never unattended.
"""


def main() -> None:
    # Gate self-check: 1-1000 chars; blend maths 184+16=200g wax total,
    # fragrance split 6.5+5+3+1.5=16g at 8.7% of the wax.
    assert 1 <= len(ENTRY) <= 1000
    assert 6.5 + 5 + 3 + 1.5 == 16
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
