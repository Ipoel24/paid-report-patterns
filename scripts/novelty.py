#!/usr/bin/env python3
import argparse
from datetime import date
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Buat artefak cek novelty jam pertama")
    parser.add_argument("--program", required=True)
    parser.add_argument("--mechanism", required=True, help="Mekanisme kandidat dalam kata sendiri")
    parser.add_argument("--asset", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--force", action="store_true", help="Timpa file lama")
    args = parser.parse_args()

    queries = [
        f'"{args.program}" "{args.mechanism}"',
        f'"{args.asset}" "{args.mechanism}" disclosed',
        f'"{args.program}" known issue "{args.mechanism}"',
        f'"{args.program}" "by design" "{args.mechanism}"',
        f'site:bugbounty.wiki "{args.mechanism}"',
        f'site:hackerone.com/reports "{args.mechanism}"',
    ]
    lines = [
        f"# Novelty {args.program}",
        "",
        f"Tanggal {date.today().isoformat()}",
        f"Aset {args.asset}",
        f"Mekanisme {args.mechanism}",
        "",
        "Isi jumlah hasil dan putusan tiap query dari pencarian nyata. Kosong berarti gerbang belum lolos.",
        "",
    ]
    for index, query in enumerate(queries, 1):
        lines.extend([
            f"## Query {index}",
            "",
            f"Query {query}",
            "Sumber BELUM DIISI",
            "Jumlah hasil BELUM DIISI",
            "Hasil terdekat BELUM DIISI",
            "Putusan BELUM DIISI",
            "",
        ])
    lines.extend([
        "## Putusan akhir",
        "",
        "Duplikat mekanisme BELUM DIISI",
        "Known issue BELUM DIISI",
        "By design BELUM DIISI",
        "Lanjut atau DROP BELUM DIISI",
        "",
    ])
    path = Path(args.out)
    if path.exists() and not args.force:
        raise SystemExit(f"File sudah ada {path}. Pakai --force bila memang mau menimpa.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
