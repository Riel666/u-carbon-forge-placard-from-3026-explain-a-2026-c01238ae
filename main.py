"""One deadpan museum wall card from the year 3026 explaining a 2026 household object, 280 characters at most.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "Remote Control, plastic, 2026: a slab of thirty-four buttons, of which a household pressed four, employed to summon moving pictures from a black rectangle while its owners argued about what to watch."


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
