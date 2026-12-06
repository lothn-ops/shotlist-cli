#!/usr/bin/env python3
"""ShotList CLI - turn a plain-text shot list into a production sheet.

Built for AI short-film shoots: you jot one shot per line while planning,
ShotList turns it into a tidy Markdown table (or CSV) with totals.

Input format (one shot per line, fields separated by | ):

    S01 | 5s | Wide | Girl waits at the bus stop in the rain | lonely
    S02 | 5s | Close-up | Her hand grips the umbrella handle | tense

Fields: ID | Duration | Shot size | Description | Mood (optional)

Usage:
    python shotlist.py example_shots.txt            # Markdown sheet
    python shotlist.py example_shots.txt --csv      # CSV
    python shotlist.py example_shots.txt -o sheet.md
"""

import argparse
import csv
import io
import sys

HEADERS = ["Shot", "Duration", "Size", "Description", "Mood"]


def parse_shots(text):
    shots = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            raise ValueError(f"line {lineno}: expected at least 4 fields "
                             f"(ID | Duration | Size | Description)")
        while len(parts) < 5:
            parts.append("")
        shots.append(parts[:5])
    return shots


def total_seconds(shots):
    total = 0.0
    for shot in shots:
        dur = shot[1].lower().removesuffix("s").strip()
        try:
            total += float(dur)
        except ValueError:
            pass
    return total


def to_markdown(shots):
    out = ["| " + " | ".join(HEADERS) + " |",
           "|" + "|".join("---" for _ in HEADERS) + "|"]
    for s in shots:
        out.append("| " + " | ".join(s) + " |")
    total = total_seconds(shots)
    out.append("")
    out.append(f"**{len(shots)} shots - total runtime {total:g}s**")
    return "\n".join(out)


def to_csv(shots):
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(HEADERS)
    writer.writerows(shots)
    return buf.getvalue().rstrip("\n")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Turn a plain-text shot list into a production sheet.")
    parser.add_argument("input", help="shot list text file")
    parser.add_argument("--csv", action="store_true",
                        help="output CSV instead of Markdown")
    parser.add_argument("-o", "--output",
                        help="write to this file instead of stdout")
    args = parser.parse_args(argv)

    with open(args.input, encoding="utf-8") as fh:
        shots = parse_shots(fh.read())

    if not shots:
        print("No shots found - is the file empty?", file=sys.stderr)
        return 1

    result = to_csv(shots) if args.csv else to_markdown(shots)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(result + "\n")
        print(f"Wrote {len(shots)} shots to {args.output}")
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
