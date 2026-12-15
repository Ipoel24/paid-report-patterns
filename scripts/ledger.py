#!/usr/bin/env python3
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import require_state, save_state

REQUIRED = [
    "program", "asset", "surface", "actor", "pay_signal", "card",
    "baseline", "tool", "rate",
]


def main():
    parser = argparse.ArgumentParser(description="Tulis baris ledger wajib sebelum request aktif")
    parser.add_argument("--file", required=True, help="File ledger JSONL")
    for field in REQUIRED:
        parser.add_argument(f"--{field.replace('_', '-')}", required=True)
    parser.add_argument("--evidence-id", help="Id bukti, dibuat otomatis bila kosong")
    parser.add_argument("--note", default="")
    parser.add_argument("--state", help="State hunt dari scope_gate")
    parser.add_argument("--target", help="Target persis di state hunt")
    args = parser.parse_args()

    values = {field: getattr(args, field).strip() for field in REQUIRED}
    empty = [field for field, value in values.items() if not value]
    if empty:
        raise SystemExit("Field kosong, request belum boleh jalan: " + ", ".join(empty))

    match = re.search(r"([0-9]+(?:\.[0-9]+)?)", values["rate"])
    if not match or float(match.group(1)) <= 0 or float(match.group(1)) > 5:
        raise SystemExit("Rate wajib angka lebih dari 0 dan maksimal 5 per detik.")
    state = None
    if args.state:
        if not args.target:
            raise SystemExit("--target wajib bila --state dipakai.")
        state = require_state(args.state, values["program"], args.target, "scope")
    now = datetime.now(timezone.utc)
    seed = json.dumps(values, sort_keys=True) + now.isoformat()
    evidence_id = args.evidence_id or "EV-" + hashlib.sha256(seed.encode()).hexdigest()[:12].upper()
    row = {
        "time_utc": now.isoformat().replace("+00:00", "Z"),
        **values,
        "evidence_id": evidence_id,
        "note": args.note.strip(),
    }
    path = Path(args.file)
    if path.is_file() and evidence_id in path.read_text(encoding="utf-8", errors="replace"):
        raise SystemExit(f"Evidence id duplikat {evidence_id}")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    if state is not None:
        state["ledger"] = {"ok": True, "file": str(path), "evidence_id": evidence_id}
        save_state(args.state, state)
    print(evidence_id)
    print(f"Ledger tertulis {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
