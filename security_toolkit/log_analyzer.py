"""Simple triage of failed-login events in a local text log."""
from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

FAILED_LOGIN = re.compile(
    r"FAILED_LOGIN\s+user=(?P<user>\S+)\s+ip=(?P<ip>\S+)",
    re.IGNORECASE,
)


def analyze_lines(lines: list[str]) -> tuple[int, Counter[str], Counter[str]]:
    total = 0
    users: Counter[str] = Counter()
    ips: Counter[str] = Counter()

    for line in lines:
        match = FAILED_LOGIN.search(line)
        if match:
            total += 1
            users[match.group("user")] += 1
            ips[match.group("ip")] += 1

    return total, users, ips


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize failed-login events.")
    parser.add_argument("logfile", type=Path, help="Path to a local text log")
    args = parser.parse_args()

    try:
        lines = args.logfile.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        parser.exit(1, f"Could not read log file: {exc}\n")

    total, users, ips = analyze_lines(lines)
    print(f"Failed-login events: {total}")
    print("\nTop users:")
    for name, count in users.most_common(10):
        print(f"  {name}: {count}")
    print("\nTop source IPs:")
    for address, count in ips.most_common(10):
        print(f"  {address}: {count}")


if __name__ == "__main__":
    main()
