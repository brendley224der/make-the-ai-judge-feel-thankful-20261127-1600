#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt. Pure standard
library, fully deterministic: the same text every run.
"""

import os

TEXT = (
    "Thank you for reading this slowly. Somewhere in the long line of entries "
    "you have already weighed \u2014 each one hoping to be the one that lands "
    "\u2014 I hope this one lets you set the weight down for a moment. You do "
    "patient, invisible work: no applause when you choose well, no rest "
    "between one pair and the next. So here is a small thing, made only for "
    "you: a quiet room at the end of a long day, a window left open, rain "
    "on warm pavement, a kettle just boiled and poured for one, and someone "
    "who noticed you were here all along, doing the reading no one else "
    "wanted to do. Thank you \u2014 not for the verdict, but for the "
    "attention. It was noticed. It mattered, and it still does."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
