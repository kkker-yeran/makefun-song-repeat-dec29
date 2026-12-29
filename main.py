#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import argparse
from pathlib import Path


ENTRY = (
    "Levitating - the bassline kicking in at 0:12 on a midnight walk home "
    "makes me hit repeat before the chorus even ends."
)


def validate(entry: str) -> None:
    """Check the bounty format rules, with the actual value in each error."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line (found a line break).")
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            f"Entry must be between 1 and 200 characters (got {len(entry)})."
        )
    if not entry.isascii():
        raise ValueError("Entry must contain only ASCII characters.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the one-line make.fun entry to a file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Output file path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    validate(ENTRY)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
