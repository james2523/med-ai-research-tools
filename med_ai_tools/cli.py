"""Command line: python -m med_ai_tools.cli dedup in.csv out.csv"""
from __future__ import annotations
import argparse, csv, sys
from .dedup import deduplicate_records

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="med-ai-tools")
    sub = parser.add_subparsers(dest="command", required=True)
    dedup = sub.add_parser("dedup", help="deduplicate a literature CSV by DOI/title")
    dedup.add_argument("input"); dedup.add_argument("output")
    args = parser.parse_args(argv)
    with open(args.input, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh); rows = list(reader); fields = reader.fieldnames or []
    kept = deduplicate_records(rows)
    with open(args.output, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields); writer.writeheader(); writer.writerows(kept)
    print(f"kept {len(kept)} of {len(rows)} records")
    return 0

if __name__ == "__main__":
    sys.exit(main())
