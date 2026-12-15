#!/usr/bin/env python3
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CLASS_FILES, REFERENCES, ROOT, read_text, split_cards

TOOLS = ["curl", "git", "grep", "jq", "python3"]
REQUIRED_TOOLS = ["curl", "git", "grep", "python3"]
REQUIRED_SCRIPTS = [
    "preflight.py", "scope_gate.py", "card_lookup.py", "ledger.py",
    "novelty.py", "novelty_gate.py", "report_scaffold.py",
    "draft_gate.py", "corpus_index.py", "router.py", "feedback.py",
]


def main():
    parser = argparse.ArgumentParser(description="Cek pemasangan skill sebelum hunt")
    parser.add_argument("--json", action="store_true", help="Keluaran JSON")
    args = parser.parse_args()

    skill = read_text(ROOT / "SKILL.md")
    paths = sorted(set(re.findall(r"references/[A-Za-z0-9._/-]+\.md", skill)))
    missing = [path for path in paths if not (ROOT / path).is_file()]
    classes = {}
    total_cards = 0
    total_urls = 0
    for name, filename in CLASS_FILES.items():
        path = REFERENCES / filename
        if not path.is_file():
            classes[name] = {"exists": False, "cards": 0, "urls": 0}
            continue
        cards = split_cards(read_text(path))
        urls = sum(len(card["urls"]) for card in cards)
        classes[name] = {"exists": True, "cards": len(cards), "urls": urls}
        total_cards += len(cards)
        total_urls += urls

    tools = {tool: bool(shutil.which(tool)) for tool in TOOLS}
    missing_scripts = [name for name in REQUIRED_SCRIPTS if not (ROOT / "scripts" / name).is_file()]
    empty_classes = [name for name, item in classes.items() if item["cards"] == 0]
    ok = (
        not missing
        and not missing_scripts
        and not empty_classes
        and all(tools[tool] for tool in REQUIRED_TOOLS)
    )
    result = {
        "ok": ok,
        "root": str(ROOT),
        "reference_paths_checked": len(paths),
        "missing": missing,
        "classes": len(classes),
        "cards": total_cards,
        "card_urls": total_urls,
        "tools": tools,
        "missing_scripts": missing_scripts,
        "empty_classes": empty_classes,
        "class_detail": classes,
    }
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("PASS" if ok else "FAIL")
        print(f"Kelas {len(classes)} kartu {total_cards} URL kartu {total_urls}")
        print(f"Path referensi dicek {len(paths)} hilang {len(missing)}")
        for path in missing:
            print(f"HILANG {path}")
        print("Tools " + " ".join(f"{name}={'ada' if found else 'tidak'}" for name, found in tools.items()))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
