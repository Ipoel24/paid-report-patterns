#!/usr/bin/env python3
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import require_state, save_state


def main():
    parser = argparse.ArgumentParser(description="Periksa artefak novelty sudah diisi dan putusannya lanjut")
    parser.add_argument("file")
    parser.add_argument("--state")
    parser.add_argument("--program")
    parser.add_argument("--target")
    args = parser.parse_args()

    text = Path(args.file).read_text(encoding="utf-8", errors="replace")
    problems = []
    if "BELUM DIISI" in text:
        problems.append("artefak novelty masih ada BELUM DIISI")
    for label in ["Duplikat mekanisme", "Known issue", "By design", "Lanjut atau DROP"]:
        if label.lower() not in text.lower():
            problems.append(f"bagian hilang {label}")
    decision = re.search(r"Lanjut atau DROP\s+(.+)", text, flags=re.IGNORECASE)
    if decision and "lanjut" not in decision.group(1).lower():
        problems.append("putusan akhir bukan lanjut")
    counts = re.findall(r"Jumlah hasil\s+([0-9]+)", text, flags=re.IGNORECASE)
    if len(counts) < 6:
        problems.append("jumlah hasil query belum lengkap 6")

    if problems:
        print("HOLD")
        for problem in problems:
            print(f"Masalah {problem}")
        return 1
    if args.state:
        if not args.program or not args.target:
            raise SystemExit("--program dan --target wajib bila --state dipakai.")
        state = require_state(args.state, args.program, args.target, "ledger")
        state["novelty"] = {"ok": True, "file": args.file}
        save_state(args.state, state)
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
