"""One-line product review of being human.

Writes a single sentence (21 words) closing with a star rating to
/output/entry.txt, as the competition requires.

The review is phrased as a defective-product complaint: birth is
treated as the product arriving in a broken state, and the usual
reassurance that it is normal becomes support dismissing the fault.
"""

import os

REVIEW = (
    'Arrived naked, screaming, and unable to hold my own head up, yet '
    'customer support calls this "normal startup behavior": 2/5 stars.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
