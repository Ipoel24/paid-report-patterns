#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CLASS_FILES, REFERENCES, extract_line, read_text, resolve_class, split_cards


def score(card, terms):
    title = card["title"].lower()
    body = card["body"].lower()
    value = 0
    for term in terms:
        value += title.count(term) * 8
        value += min(body.count(term), 12)
    return value


def main():
    parser = argparse.ArgumentParser(description="Cari kartu pola yang relevan dengan sinyal permukaan")
    parser.add_argument("query", nargs="+", help="Sinyal permukaan, contoh ssrf metadata callback")
    parser.add_argument("--class", dest="class_name", help="Batasi ke satu kelas")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    query = " ".join(args.query)
    terms = [term for term in re.findall(r"[a-z0-9]+", query.lower()) if len(term) > 2]
    names = [resolve_class(args.class_name)] if args.class_name else list(CLASS_FILES)
    found = []
    for name in names:
        path = REFERENCES / CLASS_FILES[name]
        for card in split_cards(read_text(path)):
            value = score(card, terms)
            if value <= 0:
                continue
            found.append({
                "class": name,
                "score": value,
                "title": card["title"],
                "proof": extract_line(card["body"], ["Bukti:"]),
                "low_boundary": extract_line(card["body"], ["Batas versi", "Batas yang"]),
                "urls": card["urls"][:8],
                "file": str(path.relative_to(path.parents[1])),
            })
    found.sort(key=lambda item: item["score"], reverse=True)
    found = found[: args.limit]

    if args.json:
        print(json.dumps({"query": query, "results": found}, indent=2, ensure_ascii=False))
        return 0
    if not found:
        print("Tidak ada kartu yang cocok. Jangan paksa pola, kembali ke permukaan dan invariantnya.")
        return 2
    for index, item in enumerate(found, 1):
        print(f"{index}. [{item['class']}] skor {item['score']} {item['title']}")
        if item["proof"]:
            print(f"   {item['proof']}")
        if item["low_boundary"]:
            print(f"   {item['low_boundary']}")
        print(f"   File {item['file']} URL bukti {len(item['urls'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
