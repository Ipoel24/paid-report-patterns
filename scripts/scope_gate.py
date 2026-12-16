#!/usr/bin/env python3
import argparse
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import hunt_key, save_state


def parse_target(value):
    text = value.strip().strip('"').strip("'")
    url_match = re.search(r"https?://[^\s\"']+", text)
    if url_match:
        return urlparse(url_match.group(0))
    host_match = re.search(
        r"(\*\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)+|localhost)(?::([0-9]{2,5})(?![0-9.]))?(/[^\s\"']*)?",
        text.lower(),
    )
    if not host_match:
        return urlparse("//invalid.invalid")
    wildcard = host_match.group(1) or ""
    host = host_match.group(2)
    port = f":{host_match.group(3)}" if host_match.group(3) else ""
    path = host_match.group(4) or ""
    return urlparse(f"//{wildcard}{host}{port}{path}")


def safe_port(parsed):
    try:
        return parsed.port
    except ValueError:
        return -1


def match_scope(target, patterns):
    parsed = parse_target(target)
    host = (parsed.hostname or "").lower().strip(".")
    target_port = safe_port(parsed)
    target_path = parsed.path or "/"
    for raw in patterns:
        pattern = raw.strip().lower()
        if not pattern or pattern.startswith("#"):
            continue
        if "*" in pattern and not pattern.startswith("*."):
            continue
        if " " in pattern:
            continue
        host_part = pattern[2:] if pattern.startswith("*.") else pattern
        host_part = host_part.split("/")[0].split(":")[0]
        if "." not in host_part and host_part != "localhost":
            continue
        wildcard = pattern.startswith("*.") 
        clean = pattern[2:] if wildcard else pattern
        parsed_pattern = parse_target(clean)
        pattern_host = (parsed_pattern.hostname or "").lower().strip(".")
        pattern_port = safe_port(parsed_pattern)
        pattern_path = parsed_pattern.path or "/"
        if wildcard:
            if host == pattern_host or not host.endswith("." + pattern_host):
                continue
        elif host != pattern_host:
            continue
        if pattern_port is not None and target_port != pattern_port:
            continue
        if pattern_port is None and target_port not in (None, 80, 443):
            continue
        if pattern_path != "/" and not target_path.startswith(pattern_path):
            continue
        return True, raw.strip()
    return False, ""


def valid_fee_source(value):
    host = urlparse(value).hostname or ""
    if value.startswith("https://") and "." in host:
        return True
    return Path(value).is_file()


def main():
    parser = argparse.ArgumentParser(description="Gerbang program, fee, payout, dan scope target")
    parser.add_argument("--program", required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--scope-file", required=True)
    parser.add_argument("--fee", type=float, required=True)
    parser.add_argument("--payout-max", type=float, required=True)
    parser.add_argument("--fee-source", required=True)
    parser.add_argument("--kyc", choices=["none", "free", "paid", "passport", "unknown"], default="unknown")
    parser.add_argument("--state", help="File state hunt yang ditulis saat PASS")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    patterns = Path(args.scope_file).read_text(encoding="utf-8").splitlines()
    scoped, matched = match_scope(args.target, patterns)
    reasons = []
    if not math.isfinite(args.fee) or args.fee != 0:
        reasons.append("fee submit bukan 0 dolar")
    if not math.isfinite(args.payout_max) or args.payout_max <= 0:
        reasons.append("payout tidak ada atau tidak masuk akal")
    if not scoped:
        reasons.append("target tidak cocok scope file")
    if args.kyc in ("paid", "passport"):
        reasons.append("KYC berbayar atau wajib paspor")
    if args.kyc == "unknown":
        reasons.append("syarat KYC belum terbukti")
    if not valid_fee_source(args.fee_source.strip()):
        reasons.append("bukti fee harus URL https atau file artefak yang ada")
    result = {
        "ok": not reasons,
        "program": args.program,
        "target": args.target,
        "matched_scope": matched,
        "fee": args.fee,
        "payout_max": args.payout_max,
        "fee_source": args.fee_source,
        "kyc": args.kyc,
        "reasons": reasons,
    }
    if result["ok"] and args.state:
        save_state(args.state, {
            "hunt_key": hunt_key(args.program, args.target),
            "program": args.program,
            "target": args.target,
            "scope": result,
        })
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("PASS" if result["ok"] else "STOP")
        print(f"Program {args.program} target {args.target} scope cocok {matched or 'tidak'}")
        for reason in reasons:
            print(f"Alasan {reason}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
