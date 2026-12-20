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
    parser.add_argument("--sections", action="store_true",
                        help="split answers on a line containing only ---")
    parser.add_argument("--expect", type=int, help="expected number of answers with --sections")
    parser.add_argument("--metric", choices=("han", "non_whitespace", "mixed_units"),
                        default="han", help="unit for inclusive limits (default: han)")
    parser.add_argument("--min", type=int, dest="minimum", help="minimum per answer")
    parser.add_argument("--max", type=int, dest="maximum", help="maximum per answer")
    args = parser.parse_args()
    if args.expect is not None and (not args.sections or args.expect < 1):
        parser.error("--expect requires --sections and a positive answer count")
    lo, hi = args.minimum, args.maximum
    if (lo is not None and lo < 0) or (hi is not None and hi < 0):
        parser.error("limits must be non-negative")
    if lo is not None and hi is not None and lo > hi:
        parser.error("--min cannot exceed --max")
    try:
        data = args.path.read_bytes() if args.path else sys.stdin.buffer.read()
        text = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"count_chinese_text: {error}\n")

    if not args.sections and lo is None and hi is None:
        counts = count_text(text)
        if args.json:
            print(json.dumps(counts))
        else:
            for label, count in counts.items():
                print(f"{label}: {count}")
        return

    parts = re.split(r"(?m)^[ \t]*---[ \t]*$", text) if args.sections else [text]
    answers = []
    for number, part in enumerate(parts, 1):
        counts = count_text(part)
        value = counts[args.metric]
        status = "ok"
        if not part.strip():
            status = "empty"
        elif lo is not None and value < lo:
            status = "short"
        elif hi is not None and value > hi:
            status = "long"
        answers.append({"number": number, **counts, "status": status})
    correct_count = args.expect is None or len(parts) == args.expect
    ok = correct_count and all(row["status"] == "ok" for row in answers)
    if args.json:
        print(json.dumps({"metric": args.metric, "min": lo, "max": hi,
                          "expected": args.expect, "answers": answers, "ok": ok}))
    else:
        for row in answers:
            print(f"#{row['number']} {args.metric}: {row[args.metric]} ({row['status']})")
        if not correct_count:
            print(f"expected {args.expect} answers, found {len(parts)}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
