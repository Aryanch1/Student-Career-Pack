#!/usr/bin/env python3
"""Generate a week by week career preparation plan as a markdown file.

Usage:
    python plan.py --weeks 8 --hours 2 --role backend --level beginner --out plan.md

Roles: software, backend, ai, data. Levels: beginner, intermediate.
"""

import argparse
import sys

from plangen import ROLE_NAMES, generate_plan


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate a career preparation plan.")
    parser.add_argument("--weeks", type=int, required=True, help="number of weeks (at least 3)")
    parser.add_argument("--hours", type=float, required=True, help="study hours per day (at least 1)")
    parser.add_argument("--role", required=True, choices=sorted(ROLE_NAMES),
                        help="target role: software, backend, ai, or data")
    parser.add_argument("--level", required=True, choices=["beginner", "intermediate"],
                        help="current level")
    parser.add_argument("--out", required=True, help="output markdown file")
    args = parser.parse_args(argv)

    try:
        plan = generate_plan(args.weeks, args.hours, args.role, args.level)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(plan)
    print(f"Wrote {args.out}: {args.weeks} weeks for {ROLE_NAMES[args.role]}, "
          f"{args.hours:g}h per day, level {args.level}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
