import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "references"

CLASS_FILES = {
    "access-control": "access-control.md",
    "info-disclosure": "info-disclosure.md",
    "business-logic": "business-logic.md",
    "auth-bypass": "auth-bypass.md",
    "ssrf": "ssrf.md",
    "rce": "rce.md",
    "sql-injection": "sql-injection.md",
    "xss-client-side": "xss-client-side.md",
    "file-upload-path-traversal": "file-upload-path-traversal.md",
    "race-condition": "race-condition.md",
    "crypto-token": "crypto-token.md",
    "graphql": "graphql.md",
    "oauth-saml": "oauth-saml.md",
    "deserialization-xxe-ssti": "deserialization-xxe-ssti.md",
    "cache-poisoning": "cache-poisoning.md",
    "http-smuggling": "http-smuggling.md",
    "subdomain-takeover": "subdomain-takeover.md",
    "csrf-clickjacking-redirect": "csrf-clickjacking-redirect.md",
}

ALIASES = {
    "idor": "access-control",
    "bola": "access-control",
    "sqli": "sql-injection",
    "xss": "xss-client-side",
    "oauth": "oauth-saml",
    "saml": "oauth-saml",
    "xxe": "deserialization-xxe-ssti",
    "ssti": "deserialization-xxe-ssti",
    "deserialization": "deserialization-xxe-ssti",
    "csrf": "csrf-clickjacking-redirect",
    "clickjacking": "csrf-clickjacking-redirect",
    "redirect": "csrf-clickjacking-redirect",
    "takeover": "subdomain-takeover",
    "smuggling": "http-smuggling",
    "cache": "cache-poisoning",
    "upload": "file-upload-path-traversal",
    "traversal": "file-upload-path-traversal",
    "race": "race-condition",
    "crypto": "crypto-token",
    "token": "crypto-token",
}


def resolve_class(name):
    key = name.strip().lower().replace("_", "-").replace(" ", "-")
    key = ALIASES.get(key, key)
    if key not in CLASS_FILES:
        choices = ", ".join(sorted(CLASS_FILES))
        raise SystemExit(f"Kelas tidak dikenal: {name}. Pilihan: {choices}")
    return key


def class_path(name):
    return REFERENCES / CLASS_FILES[resolve_class(name)]


def read_text(path):
    return Path(path).read_text(encoding="utf-8", errors="replace")


def split_cards(text):
    matches = list(re.finditer(r"^##\s+(Kartu\s+.+)$", text, flags=re.MULTILINE))
    headings = [match.start() for match in re.finditer(r"^##\s+.+$", text, flags=re.MULTILINE)]
    cards = []
    for match in matches:
        start = match.start()
        later = [position for position in headings if position > start]
        end = later[0] if later else len(text)
        body = text[start:end].strip()
        urls = re.findall(r"https?://[^\s)]+", body)
        cards.append({"title": match.group(1).strip(), "body": body, "urls": urls})
    return cards


def extract_line(body, prefixes):
    for line in body.splitlines():
        clean = line.strip()
        for prefix in prefixes:
            if clean.lower().startswith(prefix.lower()):
                return clean
    return ""


def hunt_key(program, target):
    seed = f"{program.strip().lower()}|{target.strip().lower()}"
    return hashlib.sha256(seed.encode()).hexdigest()[:16]


def load_state(path):
    state_path = Path(path)
    if not state_path.is_file():
        raise SystemExit(f"State hunt tidak ada {path}. Jalankan scope_gate dulu.")
    try:
        return json.loads(state_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise SystemExit(f"State hunt rusak {path}: {error}")


def save_state(path, state):
    state_path = Path(path)
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def require_state(path, program, target, stage):
    state = load_state(path)
    if state.get("hunt_key") != hunt_key(program, target):
        raise SystemExit("State hunt beda program atau target, gerbang sebelumnya tidak berlaku.")
    if not state.get(stage, {}).get("ok"):
        raise SystemExit(f"Gerbang {stage} belum PASS di state hunt.")
    return state
