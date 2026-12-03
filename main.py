"""The End Is Nigh: Funniest Doomsday Prediction — one-line entry.

Writes the prediction line to /output/entry.txt for the judge.
The gate: UTF-8 text, 1 to 200 characters, not only whitespace.
"""

import os

LINE = (
    "The world ends on 2 November 2031 at 2 a.m., the hour that happens twice, "
    "when Earth gets déjà vu so strong it quits mid-repeat."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
