#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import REFERENCES, CLASS_FILES, extract_line, read_text, require_state, resolve_class, split_cards


def main():
    parser = argparse.ArgumentParser(description="Buat rangka draf dari kartu pola terpilih")
    parser.add_argument("--class", dest="class_name", required=True)
    parser.add_argument("--card", type=int, required=True, help="Nomor kartu mulai 1")
    parser.add_argument("--program", required=True)
    parser.add_argument("--asset", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--force", action="store_true", help="Timpa file lama")
    parser.add_argument("--state", help="State hunt, wajib novelty PASS bila dipakai")
    parser.add_argument("--target", help="Target persis di state hunt")
    args = parser.parse_args()

    if args.state:
        if not args.target:
            raise SystemExit("--target wajib bila --state dipakai.")
        require_state(args.state, args.program, args.target, "novelty")
    name = resolve_class(args.class_name)
    cards = split_cards(read_text(REFERENCES / CLASS_FILES[name]))
    if args.card < 1 or args.card > len(cards):
        raise SystemExit(f"Kartu harus 1 sampai {len(cards)}")
    card = cards[args.card - 1]
    proof = extract_line(card["body"], ["Bukti:"])
    boundary = extract_line(card["body"], ["Batas versi", "Batas yang"])
    urls = "\n".join(f"- {url}" for url in card["urls"][:8])

    text = f"""# Judul BELUM DIISI

## Paket triase 30 detik

Aset persis {args.asset}
Program {args.program}
Ringkasan aktor endpoint dampak BELUM DIISI
Kelas {name}
Kartu pola {card['title']}
Bentuk bukti yang pernah dibayar {proof or 'BELUM DIISI'}
Batas versi rendah {boundary or 'BELUM DIISI'}

## Versi dan provenance

Latest stable resmi BELUM DIISI
Sumber unduhan atau commit BELUM DIISI
Config BELUM DIISI

## Setup dari instalasi bersih

1. BELUM DIISI

## Reproduksi

1. BELUM DIISI

## Hasil diharapkan

BELUM DIISI

## Hasil aktual

BELUM DIISI

## Kontrol pembanding

BELUM DIISI

## Dampak

BELUM DIISI

## Rebuttal triager terkuat dan jawabannya

Rebuttal BELUM DIISI
Bukti langsung yang mengalahkan rebuttal BELUM DIISI

## CVSS per metrik

Attack Vector BELUM DIISI
Attack Complexity BELUM DIISI
Privileges Required BELUM DIISI
User Interaction BELUM DIISI
Scope BELUM DIISI
Confidentiality BELUM DIISI
Integrity BELUM DIISI
Availability BELUM DIISI

## Referensi pola berbayar

{urls}
"""
    path = Path(args.out)
    if path.exists() and not args.force:
        raise SystemExit(f"File sudah ada {path}. Pakai --force bila memang mau menimpa.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
