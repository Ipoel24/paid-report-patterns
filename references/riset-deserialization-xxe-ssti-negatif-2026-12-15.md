# Riset deserialization XXE SSTI pembanding negatif 15 Des 2026

## Angka dulu

14 pembanding total, 12 negatif dan batas program plus 2 rendah berbayar, dengan alasan triager, vendor, atau kebijakan program yang terbaca. Isinya gadget tanpa sink mandiri, entity expansion di harness library, template injection yang ditutup Not Applicable atau Informative, deserialization yang ditutup Informative, XXE tanpa program berbayar, SSTI valid tanpa bounty, DoS yang biasanya tidak dibayar, dan dua kasus dibayar rendah karena dampak langsung sempit. Kasus kebijakan program ditandai jelas sebagai kebijakan, bukan report individual.

## Gadget dan sink tanpa batas yang ditembus

1. Kiwi.com lewat HackerOne, gadget pickle di Flask Ninja HttpBearer. Dilaporkan 27 Mar 2026, ditutup informative 15 Apr 2026 tanpa triage, https://eval.blog/research/pickle-gadget-chain-in-flask-ninja/. Alasan yang terbaca ini gadget, bukan bug mandiri, karena sink deserialization harus disediakan aplikasi lain. Pelajaran batas gadget saja tanpa sink yang terjangkau penyerang di target yang sama tidak dibayar. Pola mirip kartu deserialization sesi dan secret bocor.
2. ownCloud OwnBackup, deserialization RCE. HackerOne 562335, Informative, disclosed 1 Jul 2019, https://hackerone.com/reports/562335. Alasan rinci triager tidak diceritakan di indeks yang dibaca, status Informative terbaca. Pelajaran batas klaim RCE deserialization di aplikasi backup tetap bisa berakhir Informative, jadi jalur input dan posisi penyerang harus eksplisit. Pola mirip kartu Java gadget dan PHP unserialize.
3. Django, deserialization of potentially malicious data to RCE. HackerOne 1415436, Informative, disclosed 14 Jan 2022, https://hackerone.com/reports/1415436. Alasan rinci tidak diceritakan di indeks. Pelajaran batas judul RCE tidak cukup, framework menuntut jalur data penyerang yang nyata. Pola mirip kartu YAML dan sesi.
4. Ruby XMLRPC, tidak membatasi kelas yang bisa dideserialisasi. HackerOne 1189419, Informative, disclosed 1 Aug 2023, https://hackerone.com/reports/1189419. Alasan rinci tidak diceritakan di indeks. Pelajaran batas loader tanpa batas kelas di library saja belum tentu dibayar tanpa aplikasi korban yang mengeksposnya. Pola mirip kartu YAML tag kelas.

## Entity expansion dan XXE tanpa dampak data

5. Central Security Project, Pippo XML entity expansion billion laughs. HackerOne 506791, Informative, disclosed 10 Jun 2019 menurut indeks, https://hackerone.com/reports/506791. Bukti di report berupa Java main method klien library yang crash karena payload. Alasan status Informative terbaca, teks alasan triager tidak diceritakan. Pelajaran batas crash harness library sendiri bukan dampak ke aplikasi korban. Pola mirip pola cadangan billion laughs.
6. Google, kebijakan DoS pada billion laughs Google Sites. Payout 500 dolar AS sebagai pengecualian, https://blog.intothesymmetry.com/2018/12/billion-laugh-attack-in.html. Alasan yang terbaca peneliti mencatat Google biasanya tidak membayar bounty untuk DoS. Ini kebijakan program yang diceritakan peneliti, bukan penolakan report ini. Pelajaran batas entity expansion DoS murni umumnya di luar bayaran. Pola mirip pola cadangan billion laughs.
7. Zivver, SVG profile picture upload XXE ke SSRF. HackerOne 897244, tahun 2020 menurut sumber sekunder, https://hackerone.com/reports/897244. Alasan yang terbaca Zivver tidak punya program berbayar saat itu. Pelajaran batas mekanisme kuat tetap nol bila program tidak membayar. Pola mirip kartu XXE file read dan SSRF.
8. Coinbase, XXE di OAuth app logo. HackerOne 104620, Informative, disclosed 16 Dec 2015, https://hackerone.com/reports/104620. Alasan rinci tidak diceritakan di sumber yang dibaca. Pelajaran batas XXE di permukaan logo aplikasi pihak ketiga bisa berakhir Informative. Pola mirip kartu XXE.

## SSTI yang ditutup atau tidak dibayar

9. curl, SSTI leads to command injection. HackerOne 3584149, Not Applicable, severity None, disclosed 4 Mar 2026, https://hackerone.com/reports/3584149. Alasan rinci tidak diceritakan di halaman yang terambil. Pelajaran batas klaim SSTI ke command injection di proyek non web ditutup tanpa severity. Pola mirip kartu SSTI.
10. Node.js modules lodash, template injection. HackerOne 904672, Informative, disclosed 28 Jun 2021, https://hackerone.com/reports/904672. Alasan rinci tidak diceritakan di indeks. Pelajaran batas template library yang memang mengevaluasi template dari pengembang bukan SSTI aplikasi. Pola mirip kartu SSTI.
11. Glovo, SSTI di name signup. HackerOne 1104349, valid tetapi program tidak menawarkan bounty menurut sumber yang dibaca, https://hackerone.com/reports/1104349. Ini batas program, bukan penolakan triager. Pelajaran batas cek bayaran program sebelum menghabiskan waktu di kelas langka ini. Pola mirip kartu SSTI.
12. Infomaniak, kebijakan page editor dan site creator. Kebijakan program, bukan report individual, https://yeswehack.com/programs/infomaniak-bug-bounty-program. Alasan yang terbaca admin situs memang boleh mengedit halaman dan menyisipkan JavaScript atau HTML, itu perilaku yang disengaja, dan report dari jalur itu tidak diterima untuk reward. Pelajaran batas template atau editor yang memang hak admin tepercaya bukan SSTI. Pola mirip kartu SSTI template yang bisa diedit.

## Dibayar rendah karena dampak langsung sempit

13. ALR, XXE XML RPC naik ke Redis session store. Payout awal 1.000 dolar AS lalu naik final 10.000 dolar AS, https://0xalr.github.io/writeups/xxe-to-redis-session-store-exposure/. Alasan harga awal yang terbaca tim menilai dampak terbatas dan berkas environ proses tidak bisa dibaca, harga naik sesudah layanan internal dan Redis terbukti. Nama program tidak terbaca jadi kasus ini tidak masuk daftar inti berbayar. Pelajaran batas XXE callback dan file read terbatas dihargai rendah, lompatan harga datang dari bukti layanan internal. Pola mirip kartu XXE.
14. Rantai shortcode ke WPML Twig SSTI dan oEmbed SSRF di program crypto tidak bernama. Payout final 150 dolar AS, https://skelli.win/posts/blog/cve-2024-13346-bug-bounty/. Alasan yang terbaca triager menilai low karena dampak langsung hanya SSRF dan IP leak, rantai RCE tidak dibuktikan. Pelajaran batas SSTI yang berhenti di SSRF kecil dihargai rendah walau rantai teoritisnya RCE. Pola mirip kartu SSTI.

## Tidak dihitung

HubSpot reflected XSS dan SSTI 399462 payout 0 tetapi alasan tidak terbaca, tidak dihitung. Rails UJS test server ERB SSTI 942103 valid di development test server tetapi status bayar dan alasan vendor tidak terbaca, tidak dihitung. Weblate billion laughs 4094236 dan c3p0 billion laughs 509315 valid tetapi nominal dan alasan tidak terbaca, tidak dihitung.
