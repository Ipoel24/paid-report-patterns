#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

REQUIRED = {
    "paket triase": "paket triase 30 detik",
    "latest stable": "latest stable",
    "provenance": "provenance",
    "setup bersih": "setup dari instalasi bersih",
    "reproduksi": "reproduksi",
    "hasil diharapkan": "hasil diharapkan",
    "hasil aktual": "hasil aktual",
    "kontrol pembanding": "kontrol pembanding",
    "dampak": "dampak",
    "rebuttal": "rebuttal triager",
    "cvss": "cvss per metrik",
}

SYNTHETIC = ["synthetic", "sintetis", "mock saja", "penanda buatan", "record uji saja"]


def main():
    parser = argparse.ArgumentParser(description="Gerbang draf sebelum disampaikan")
    parser.add_argument("draft")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    text = Path(args.draft).read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    problems = []
    warnings = []
    for label, needle in REQUIRED.items():
        if needle not in lower:
            problems.append(f"bagian hilang {label}")
    placeholders = len(re.findall(r"BELUM DIISI|TODO|TBD|XXX", text, flags=re.IGNORECASE))
    if placeholders:
        problems.append(f"placeholder belum diisi {placeholders}")
    if "—" in text or "–" in text:
        problems.append("em dash atau en dash ditemukan")
    if re.search(r"\s-\s", text):
        warnings.append("spaced dash ditemukan, cek perlu atau tidak")
    for word in SYNTHETIC:
        if word in lower and "bukan synthetic" not in lower and "bukan sintetis" not in lower:
            problems.append(f"bukti synthetic mengaku sendiri {word}")
    sections = re.split(r"^##\s+", text, flags=re.MULTILINE)[1:]
    for section in sections:
        title, _, body = section.partition("\n")
        words = re.findall(r"[A-Za-z0-9]{3,}", body)
        unique = {word.lower() for word in words}
        if len(words) < 12 or len(unique) < 8:
            problems.append(f"bagian terlalu kosong {title.strip()}")
    version = re.search(r"Latest stable resmi\s+(.+)", text, flags=re.IGNORECASE)
    if not version or not re.search(r"[0-9]+\.[0-9]+", version.group(1)):
        problems.append("latest stable belum menyebut nomor versi")
    cvss_values = {
        "Attack Vector": ["network", "adjacent", "local", "physical"],
        "Attack Complexity": ["low", "high"],
        "Privileges Required": ["none", "low", "high"],
        "User Interaction": ["none", "required"],
        "Scope": ["unchanged", "changed"],
        "Confidentiality": ["none", "low", "high"],
        "Integrity": ["none", "low", "high"],
        "Availability": ["none", "low", "high"],
    }
    for metric, choices in cvss_values.items():
        found = re.search(rf"{metric}\s+([A-Za-z]+)", text, flags=re.IGNORECASE)
        if not found or found.group(1).lower() not in choices:
            problems.append(f"nilai CVSS belum valid {metric}")
    if len(text.strip()) < 1200:
        warnings.append("draf pendek, cek setup dan dampak cukup atau tidak")

    result = {"ok": not problems, "problems": problems, "warnings": warnings, "bytes": len(text.encode())}
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("PASS" if result["ok"] else "HOLD")
        for item in problems:
            print(f"Masalah {item}")
        for item in warnings:
            print(f"Peringatan {item}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
