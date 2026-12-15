#!/usr/bin/env python3
import argparse
import json
import re

ROUTES = [
    {
        "class": "ssrf",
        "file": "references/ssrf.md",
        "keywords": ["ssrf", "fetch url", "import url", "webhook", "callback", "metadata", "pdf renderer", "thumbnail", "link preview", "url preview"],
        "pay_signal": "isi internal atau kredensial metadata terbaca dari posisi server",
        "stop_signal": "callback host sendiri, pingback DNS, atau fetch publik saja",
    },
    {
        "class": "graphql",
        "file": "references/graphql.md",
        "keywords": ["graphql", "mutation", "query node", "gid", "relay", "introspection"],
        "pay_signal": "field atau mutation lintas tenant terbaca atau berubah",
        "stop_signal": "introspection terbuka tanpa data atau aksi sensitif",
    },
    {
        "class": "oauth-saml",
        "file": "references/oauth-saml.md",
        "keywords": ["oauth", "saml", "sso", "redirect uri", "authorization code", "consent", "assertion"],
        "pay_signal": "code atau token korban jatuh ke pihak penyerang dan sesi bisa diambil",
        "stop_signal": "redirect longgar tanpa code token atau sesi yang bocor",
    },
    {
        "class": "access-control",
        "file": "references/access-control.md",
        "keywords": ["role", "tenant", "permission", "admin panel", "object owner", "authorization", "privilege", "api endpoint", "endpoint", "websocket", "plugin endpoint", "channel member", "team member"],
        "pay_signal": "aktor rendah membaca atau mengubah objek milik pihak lain",
        "stop_signal": "objek sendiri, data publik, atau admin penuh yang memang dipercaya",
    },
    {
        "class": "auth-bypass",
        "file": "references/auth-bypass.md",
        "keywords": ["login bypass", "password reset", "mfa", "otp", "session fixation", "forgot password", "magic link", "session", "auth", "authentication", "webrtc token", "join token"],
        "pay_signal": "sesi akun korban didapat tanpa kredensial sahnya",
        "stop_signal": "enumerasi akun atau pesan error beda saja",
    },
    {
        "class": "business-logic",
        "file": "references/business-logic.md",
        "keywords": ["checkout", "coupon", "discount", "refund", "wallet", "balance", "price", "payment", "invoice", "quota"],
        "pay_signal": "uang, saldo, kuota, atau barang berpindah melawan aturan bisnis",
        "stop_signal": "tampilan harga berubah tetapi transaksi akhir tetap benar",
    },
    {
        "class": "race-condition",
        "file": "references/race-condition.md",
        "keywords": ["race", "parallel request", "double spend", "redeem twice", "concurrent", "limit bypass"],
        "pay_signal": "aksi terbatas berhasil lebih dari batasnya dalam balapan nyata",
        "stop_signal": "request paralel hanya membuat error tanpa hasil ganda",
    },
    {
        "class": "file-upload-path-traversal",
        "file": "references/file-upload-path-traversal.md",
        "keywords": ["upload", "attachment", "avatar", "path traversal", "download file", "zip slip", "archive extract"],
        "pay_signal": "file di luar folder tujuan terbaca atau file aktif jalan di konteks korban",
        "stop_signal": "upload file aneh tersimpan inert tanpa dibaca atau dijalankan",
    },
    {
        "class": "xss-client-side",
        "file": "references/xss-client-side.md",
        "keywords": ["xss", "stored script", "dom", "postmessage", "markdown render", "html injection", "svg upload"],
        "pay_signal": "script jalan di sesi korban pada origin tepercaya",
        "stop_signal": "self xss atau script hanya jalan di konteks pembuatnya",
    },
    {
        "class": "sql-injection",
        "file": "references/sql-injection.md",
        "keywords": ["sql", "query parameter", "sort parameter", "filter injection", "database error"],
        "pay_signal": "data database di luar hak aktor terbaca atau berubah",
        "stop_signal": "error database saja tanpa data atau kontrol query",
    },
    {
        "class": "rce",
        "file": "references/rce.md",
        "keywords": ["rce", "command execution", "template command", "plugin install", "code execution", "shell", "plugin", "extension", "webhook command", "slash command"],
        "pay_signal": "perintah pilihan penyerang jalan di host target",
        "stop_signal": "admin penuh yang memang boleh menjalankan kode",
    },
    {
        "class": "deserialization-xxe-ssti",
        "file": "references/deserialization-xxe-ssti.md",
        "keywords": ["xxe", "xml parser", "ssti", "template injection", "unserialize", "deserialization", "yaml load"],
        "pay_signal": "file lokal terbaca, objek berbahaya terbentuk, atau template mencapai eksekusi",
        "stop_signal": "parser error atau refleksi template tanpa isi dan aksi",
    },
    {
        "class": "cache-poisoning",
        "file": "references/cache-poisoning.md",
        "keywords": ["cache", "cdn", "cache key", "unkeyed header", "poisoning"],
        "pay_signal": "respons racun tersaji ke korban lain dari cache bersama",
        "stop_signal": "respons aneh hanya kembali ke penyerang sendiri",
    },
    {
        "class": "http-smuggling",
        "file": "references/http-smuggling.md",
        "keywords": ["smuggling", "desync", "content length", "transfer encoding", "request splitting"],
        "pay_signal": "request korban berikutnya tercemar atau responsnya tertukar",
        "stop_signal": "timing beda saja tanpa kontaminasi request lain",
    },
    {
        "class": "subdomain-takeover",
        "file": "references/subdomain-takeover.md",
        "keywords": ["subdomain", "dangling dns", "cname", "takeover", "unclaimed bucket"],
        "pay_signal": "subdomain resmi bisa diklaim dan menyajikan konten penyerang",
        "stop_signal": "DNS mati tetapi layanan tujuan tidak bisa diklaim",
    },
    {
        "class": "csrf-clickjacking-redirect",
        "file": "references/csrf-clickjacking-redirect.md",
        "keywords": ["csrf", "clickjacking", "open redirect", "state changing get", "iframe embed"],
        "pay_signal": "aksi sensitif korban jalan atau korban diarahkan dari domain tepercaya ke tujuan penyerang dengan dampak nyata",
        "stop_signal": "redirect publik tanpa token, sesi, atau aksi sensitif",
    },
    {
        "class": "crypto-token",
        "file": "references/crypto-token.md",
        "keywords": ["jwt", "token signature", "random token", "encryption", "hash collision", "api key format", "token", "webrtc", "api key", "secret key", "bearer"],
        "pay_signal": "token palsu diterima atau rahasia bisa dipulihkan",
        "stop_signal": "format token lemah di teori tanpa token yang diterima",
    },
    {
        "class": "info-disclosure",
        "file": "references/info-disclosure.md",
        "keywords": ["info disclosure", "secret leak", "config exposed", "debug endpoint", "source map", "backup file", "api", "config", "debug", "version endpoint"],
        "pay_signal": "rahasia atau data privat pihak lain terbaca",
        "stop_signal": "versi, banner, atau data publik saja",
    },
]


def route(surface):
    text = surface.lower()
    scored = []
    for item in ROUTES:
        score = 0
        hits = []
        for keyword in item["keywords"]:
            if keyword in text:
                score += 3 if " " in keyword else 1
                hits.append(keyword)
        if score:
            scored.append({**item, "score": score, "hits": hits})
    scored.sort(key=lambda item: item["score"], reverse=True)
    return scored


def main():
    parser = argparse.ArgumentParser(description="Router permukaan ke satu file kelas, sinyal bayar, dan sinyal berhenti")
    parser.add_argument("surface", nargs="+")
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    surface = " ".join(args.surface)
    results = route(surface)[: args.limit]
    if args.json:
        print(json.dumps({"surface": surface, "routes": results}, indent=2, ensure_ascii=False))
        return 0 if results else 2
    if not results:
        print("Tidak ada rute cocok. Jangan paksa kelas, tulis invariant permukaannya dulu.")
        return 2
    for index, item in enumerate(results, 1):
        print(f"{index}. {item['class']} skor {item['score']} buka {item['file']}")
        print(f"   Sinyal bayar {item['pay_signal']}")
        print(f"   Sinyal berhenti {item['stop_signal']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
