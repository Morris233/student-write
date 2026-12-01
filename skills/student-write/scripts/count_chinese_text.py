#!/usr/bin/env python3
"""Count Han characters, non-space code points, and simple mixed units."""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


def count_text(text: str) -> dict[str, int]:
    han = sum(
        character == "〇" or unicodedata.name(character, "").startswith(
            ("CJK UNIFIED IDEOGRAPH-", "CJK COMPATIBILITY IDEOGRAPH-")
        )
        for character in text
    )
    return {
        "han": han,
        "non_whitespace": sum(not character.isspace() for character in text),
        "mixed_units": han + len(re.findall(r"[A-Za-z0-9]+", text)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, help="UTF-8 file (default: stdin)")
    parser.add_argument("--json", action="store_true", help="emit a JSON object")
    args = parser.parse_args()
    try:
        data = args.path.read_bytes() if args.path else sys.stdin.buffer.read()
        counts = count_text(data.decode("utf-8-sig"))
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"count_chinese_text: {error}\n")

    if args.json:
        print(json.dumps(counts))
    else:
        for label, count in counts.items():
            print(f"{label}: {count}")


if __name__ == "__main__":
    main()
