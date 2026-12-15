# Scripts Paid Report Patterns

Script ini lapisan eksekusi skill. Korpus tetap sumber pola dan batas bukti, script menjalankan gerbang dan membuat artefak hunt supaya aturan tidak berhenti jadi catatan.

Semua script hanya memakai Python standard library. Jalankan dari root skill.

## Urutan hunt

1. Cek pemasangan.

```bash
python3 scripts/preflight.py
```

2. Gerbang program sebelum recon aktif. Fee wajib 0, payout wajib ada, target wajib cocok scope file.

```bash
python3 scripts/scope_gate.py --program NamaProgram --target https://api.example.com --scope-file scope.txt --fee 0 --payout-max 1000 --fee-source https://example.com/program --kyc free --state state/hunt.json
```

3. Router permukaan ke satu file kelas, sinyal bayar, dan sinyal berhenti.

```bash
python3 scripts/router.py link preview webhook metadata
```

4. Cari kartu dari sinyal permukaan. Hasilnya arah periksa dan batas versi rendah, bukan bukti bug.

```bash
python3 scripts/card_lookup.py ssrf metadata callback --limit 5
python3 scripts/card_lookup.py graphql node authorization --class graphql
```

5. Tulis ledger sebelum request aktif pertama. Field kosong membuat script berhenti.

```bash
python3 scripts/ledger.py --file state/program.jsonl --program NamaProgram --asset api.example.com --surface fetch-url --actor unauth --pay-signal metadata-terbaca --card ssrf-kartu-1 --baseline url-publik-normal --tool curl --rate 1-per-detik --state state/hunt.json --target https://api.example.com
```

6. Buat artefak novelty jam pertama, lalu isi hasil pencarian nyata.

```bash
python3 scripts/novelty.py --program NamaProgram --mechanism "fetch mencapai metadata" --asset api.example.com --out novelty.md
```

7. Periksa novelty sudah diisi dan putusannya lanjut. State mengikat scope, ledger, dan novelty ke program plus target yang sama.

```bash
python3 scripts/novelty_gate.py novelty.md --state state/hunt.json --program NamaProgram --target https://api.example.com
```

8. Buat rangka draf dari kartu terpilih sesudah dampak terbukti dan novelty PASS.

```bash
python3 scripts/report_scaffold.py --class ssrf --card 1 --program NamaProgram --asset api.example.com --out draft.md --state state/hunt.json --target https://api.example.com
```

9. Gerbang draf. Placeholder, bagian hilang, dan dash terlarang membuat hasil HOLD.

```bash
python3 scripts/draft_gate.py draft.md
```

10. Audit korpus. Kartu kuat yang URL buktinya kurang dari 5 ditandai lemah.

```bash
python3 scripts/corpus_index.py --strict
```

## Batas script

Script tidak mengirim request ke target, tidak submit laporan, dan tidak memutuskan bug valid. Keputusan dampak tetap dari bukti hunt, kontrol pembanding, novelty, dan rebuttal triager.

11. Catat hasil triager sebagai test case gerbang. Gerbang yang membunuh temuan diterima membuat cek gagal.

```bash
python3 scripts/feedback.py add --file state/feedback.jsonl --program NamaProgram --class ssrf --card kartu-1 --outcome informative --gate-verdict pass --reason "callback saja"
python3 scripts/feedback.py check --file state/feedback.jsonl
```

Template file nyata ada di templates/scope.json dan templates/ledger-row.json.
