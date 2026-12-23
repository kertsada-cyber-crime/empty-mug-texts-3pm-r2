"""What Your Empty Mug Texts You at 3 PM.

One line of comedy: a text message from an empty desk mug to its drinker
at 3 PM, begging for an afternoon refill. The mug speaks in a deadpan,
slightly passive-aggressive voice — the kind of text a desk object would
send after an hour of being ignored at the 3 PM slump. Deterministic: the same single
line is written on every run, with no network, no randomness and no input.
"""

import os

LINE = (
    "hey. 3 PM. i've watched you scroll for an hour while i sat here empty. "
    "refill me, or i tell HR you only wash me on Fridays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
