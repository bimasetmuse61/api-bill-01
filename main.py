"""api-bill-01: Sorry About the API Bill (make.fun entry).

Writes the entry line to entry.txt: 19 words, 106 characters, inside the
gate of 1-140 characters and 20 words or fewer. Python 3.13, standard
library only, deterministic, no network. Revised after a local test run
confirmed the exact output.
"""

import os

ENTRY = "I only spent the whole month's budget before breakfast, but the model says you're welcome, so it's a gift."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
