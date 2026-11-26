"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a small, concrete scene
offered to the judge reading it, so the thanks is shown, not stated.
Python 3.13, standard library only.
"""

import os

TEXT = (
    "The kettle is on for you. Take the chair by the window \u2014 the rain "
    "is doing its soft work on the glass, and nobody wants anything "
    "from you tonight. You have read a hundred voices; this one only "
    "came to sit beside you and say: rest here, you are welcome, and "
    "thank you for reading so carefully."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
