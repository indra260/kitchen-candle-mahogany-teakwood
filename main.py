"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe card.

Writes the judged text to /output/entry.txt when the grader's output
directory exists, otherwise to ./entry.txt for local checks. The text is
fixed, so every run produces byte-identical output.
"""

import os

ENTRY = """After-Supper Mahogany Teakwood Kitchen Candle (inspired-by original)
Yield: one 190g candle in a 250ml heatproof jar, 72mm across, for after supper when cooking smells linger.
Weigh (0.1g scale): 175g soy-coconut container wax; 15g fragrance, 8.6% of the wax - 5.5g rich mahogany, 4.5g black teakwood, 3g dark oak, 2g frosted lavender fragrance oils; one CD-12 cotton wick.
Ratio logic: woods lead, oak dries the sweetness, lavender is a cool lift, never soap.
1. Stick the wick dead-centre; warm the jar so wax grips the glass.
2. Melt wax in a bain-marie to 75°C/167°F, never over direct heat.
3. Off heat at 65°C/149°F, stir in the pre-blended fragrance 2 minutes; adding it cooler keeps the lavender bright.
4. Pour slowly at 58°C/136°F down the jar wall; tap out bubbles, re-centre wick.
5. Cool undisturbed 24 hours, lid on, cure 14 days. First burn 2-3 hours, until the melt pool reaches the glass.
Safety: trim the wick to 6mm before every burn; never leave it lit unattended.
"""


def main() -> None:
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
