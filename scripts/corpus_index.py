#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CLASS_FILES, REFERENCES, extract_line, read_text, split_cards


def main():
    parser = argparse.ArgumentParser(description="Indeks korpus dan audit syarat kartu")
    parser.add_argument("--out", help="Tulis JSON ke file ini")
    parser.add_argument("--strict", action="store_true", help="Gagal bila kartu kuat kurang dari 5 URL")
    args = parser.parse_args()

    index = {"classes": {}, "total_cards": 0, "total_urls": 0, "weak_cards": []}
    for name, filename in CLASS_FILES.items():
        cards = []
        for card in split_cards(read_text(REFERENCES / filename)):
            item = {
                "title": card["title"],
                "proof": extract_line(card["body"], ["Bukti:"]),
                "urls": card["urls"],
                "url_count": len(card["urls"]),
            }
            cards.append(item)
            if len(card["urls"]) < 5:
                index["weak_cards"].append({"class": name, "title": card["title"], "url_count": len(card["urls"])})
        index["classes"][name] = {"file": filename, "cards": cards}
        index["total_cards"] += len(cards)
        index["total_urls"] += sum(card["url_count"] for card in cards)

    payload = json.dumps(index, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(payload + "\n", encoding="utf-8")
        print(args.out)
    print(f"Kelas {len(index['classes'])} kartu {index['total_cards']} URL {index['total_urls']} kartu URL kurang 5 ada {len(index['weak_cards'])}")
    for item in index["weak_cards"]:
        print(f"LEMAH {item['class']} URL {item['url_count']} {item['title']}")
    return 1 if args.strict and index["weak_cards"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
