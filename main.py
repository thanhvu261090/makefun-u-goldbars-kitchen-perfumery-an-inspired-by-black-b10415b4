#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Black Opium recipe (stdlib only).

Writes entry.txt to MAKEFUN_OUTPUT_DIR (default /output) and prints it.

Finisher note: the balance is coffee kept dark and bitter against
vanilla, with jasmine glowing over cedar and patchouli; pear and
pink pepper sparkle first. Stdlib only, deterministic.
"""
import os

ENTRY = """Midnight Kitchen - inspired by Black Opium's public notes, not its proprietary formula.

30.0g batch:
24.0g perfumer's ethanol
1.4g vanilla absolute
1.1g black coffee CO2 extract
1.0g cedarwood oil
0.8g jasmine absolute
0.6g patchouli oil
0.5g orange blossom absolute
0.4g pear accord
0.2g pink pepper oil
Total: 30.0g

Method: In a glass bottle, dissolve vanilla and coffee in ethanol, swirling in warm (not hot) water. Add cedar and patchouli, then jasmine and orange blossom. Finish with pear and pink pepper. Cap and shake 1 minute.

Macerate 3-4 weeks in a dark, cool place, shaking daily for week 1. Rest 2 days, then filter through a coffee filter into a spray bottle.

The trick: keep coffee dark and bitter against vanilla, so it reads as deep gourmand night perfume, not cafe syrup. Jasmine glows over the base; pear and pink pepper sparkle first.

Safety: flammable. Patch-test on inner elbow, wait 24 hours; do not use on broken skin or near eyes. Stop if irritated.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
