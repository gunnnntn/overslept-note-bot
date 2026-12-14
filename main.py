"""Entry for the make.fun bounty: The Funniest Excuse You Overslept With.

Writes one line (<=120 characters) to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). Python standard library only.
"""

import os

ENTRY = (
    "My toddler unplugged my clock to charge a plastic dinosaur. "
    "It roared at seven; I didn't."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
