"""Santa's excuse for delivering the wrong gift.

Writes one funny line (113 chars, within the 1-200 gate) to
/output/entry.txt. Deterministic, standard library only, no secrets.
The joke: a child's handwriting turned "puppy" into "poppy", so Santa
delivered a flower and cheerfully tells the kid to treat it like a dog;
the punch lands in the final words.
"""

import os

LINE = (
    "Ho ho, sorry! Your handwriting turned 'puppy' into 'poppy,' "
    "so water your gift daily and tell it it's a good boy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
