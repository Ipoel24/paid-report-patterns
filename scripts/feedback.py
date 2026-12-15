#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

OUTCOMES = ["accepted", "paid", "duplicate", "informative", "not-applicable", "rejected"]


def load(path):
    file_path = Path(path)
    if not file_path.is_file():
        return []
    return [json.loads(line) for line in file_path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main():
    parser = argparse.ArgumentParser(description="Catat hasil triager sebagai test case gerbang")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add")
    add.add_argument("--file", required=True)
    add.add_argument("--program", required=True)
    add.add_argument("--class", dest="class_name", required=True)
    add.add_argument("--card", required=True)
    add.add_argument("--outcome", choices=OUTCOMES, required=True)
    add.add_argument("--payout", type=float, default=0)
    add.add_argument("--gate-verdict", choices=["pass", "hold", "drop"], required=True)
    add.add_argument("--reason", required=True)

    check = sub.add_parser("check")
    check.add_argument("--file", required=True)

    args = parser.parse_args()
    if args.command == "add":
        row = {
            "time_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "program": args.program,
            "class": args.class_name,
            "card": args.card,
            "outcome": args.outcome,
            "payout": args.payout,
            "gate_verdict": args.gate_verdict,
            "reason": args.reason,
        }
        path = Path(args.file)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
        print("Tercatat")
        return 0

    rows = load(args.file)
    false_kills = [
        row for row in rows
        if row["outcome"] in ("accepted", "paid") and row["gate_verdict"] in ("hold", "drop")
    ]
    false_passes = [
        row for row in rows
        if row["outcome"] in ("duplicate", "informative", "not-applicable", "rejected")
        and row["gate_verdict"] == "pass"
    ]
    print(f"Kasus {len(rows)} gerbang membunuh temuan diterima {len(false_kills)} gerbang meloloskan temuan mati {len(false_passes)}")
    for row in false_kills:
        print(f"GERBANG SALAH {row['program']} {row['class']} {row['card']} hasil {row['outcome']} alasan {row['reason']}")
    for row in false_passes:
        print(f"LOLOS MATI {row['program']} {row['class']} {row['card']} hasil {row['outcome']} alasan {row['reason']}")
    return 1 if false_kills else 0


if __name__ == "__main__":
    raise SystemExit(main())
