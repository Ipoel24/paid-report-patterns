# Riset pembanding negatif SSRF

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di ssrf.md.

Hasil utama 13 kasus negatif dengan alasan triager atau vendor yang terbaca dari sumber yang dibuka. Rinciannya 7 kasus report individual, 4 di HackerOne dan 3 di Bugzilla Mozilla sebagai vendor direct, plus 6 kasus kebijakan program yang menyatakan batas penolakannya secara eksplisit, dari Shopify, Netflix, YesWeHack, DigitalOcean lewat Intigriti, Bugcrowd VRT, dan Braze. Kasus kebijakan ditandai jelas sebagai kebijakan, bukan report individual, supaya tidak tercampur hitungannya. Intigriti dan YesWeHack untuk report negatif individual tidak menghasilkan alasan triager yang terbaca, yang terbaca hanya aturan programnya.

## Tema 1. Fetch publik memang fitur, callback ke host penyerang bukan dampak

### 1. Shopify, add image from URL dianggap fitur connect ke host arbitrer

Program Shopify. Platform HackerOne. URL https://hackerone.com/reports/67377 Tanggal 11 Jun 2015. Status akhir report ini akhirnya resolved sebagai duplikat report lain, tetapi vonis awalnya Not Applicable dan alasan awalnya yang menjadi pelajaran batas.

Alasan triager diringkas: fitur itu memang dimaksudkan connect ke host arbitrer, dan memindai internet dari host Shopify tidak dianggap masalah keamanan oleh program.

Mirip pola fetch URL dan image proxy.

Pelajaran batas: kemampuan server mengambil URL publik dan memindai port publik belum menembus batas. Versi berbayar butuh tujuan internal, metadata, sheriff internal, atau data yang kembali dari jaringan privat.

### 2. Mozilla Observatory, scanner memang mengambil URL eksternal

Program Mozilla Observatory. Platform Bugzilla Mozilla direct. URL https://bugzilla.mozilla.org/show_bug.cgi?id=1724301 Tanggal tidak terbaca persis di sumber yang dibuka. Status akhir RESOLVED INVALID.

Alasan vendor diringkas: perilaku itu diharapkan karena Observatory adalah layanan untuk memindai dan menilai layanan eksternal, peneliti harus menunjukkan akses ke resource internal untuk klaim SSRF.

Mirip pola fetch URL publik.

Pelajaran batas: callback Collaborator dari layanan scanner adalah bukti fitur bekerja. Tanpa jangkauan internal, report gugur.

### 3. Mozilla Pocket save URL, blind SSRF tanpa bukti internal

Program Mozilla Pocket. Platform Bugzilla Mozilla direct. URL https://bugzilla.mozilla.org/show_bug.cgi?id=1810997 Tanggal tidak terbaca persis di sumber yang dibuka. Status akhir RESOLVED INVALID.

Alasan vendor diringkas: perilaku menyimpan URL adalah perilaku yang dimaksudkan aplikasi, SSRF di luar scope kecuali peneliti membuktikan bisa mencapai resource internal layanan.

Mirip pola blind SSRF callback.

Pelajaran batas: fitur simpan tautan memang fetch. Yang dibayar adalah tembusnya ke internal, bukan fetchnya.

### 4. Kebijakan Shopify, interaksi HTTP atau DNS sederhana bukan kerentanan

Program Shopify. Platform HackerOne, kasus kebijakan bukan report individual. URL https://www.shopify.com/bugbounty/criteria Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Informative atau Not Applicable untuk SSRF sederhana.

Alasan vendor diringkas: SSRF teknis mungkin di beberapa tempat, tetapi interaksi HTTP atau DNS sederhana sendirian tidak dianggap kerentanan, program menyediakan instance SSRF sheriff internal untuk validasi.

Mirip pola blind SSRF callback.

Pelajaran batas: di program dengan sheriff, bukti yang dihargai adalah mencapai sheriff internal, bukan callback ke server sendiri.

### 5. Kebijakan Netflix, blind SSRF tanpa dampak terbukti

Program Netflix. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/netflix Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Informative untuk yang valid tetapi tidak berdampak.

Alasan vendor diringkas: blind SSRF tanpa dampak yang ditunjukkan masuk daftar known issue dan tidak diberi bounty.

Mirip pola blind SSRF.

Pelajaran batas: blind harus naik jadi oracle internal, data, atau aksi. Callback saja berhenti di informative.

### 6. Kebijakan YesWeHack, blind SSRF pingback DNS non qualifying

Program YesWeHack. Platform YesWeHack, kasus kebijakan bukan report individual. URL https://yeswehack.com/programs/yes-we-hack Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah non qualifying.

Alasan vendor diringkas: blind SSRF tanpa dampak langsung, contohnya pingback DNS, masuk daftar non qualifying walau SSRF dengan dampak termasuk qualifying.

Mirip pola blind SSRF DNS only.

Pelajaran batas: DNS pingback adalah sinyal paling lemah. Butuh koneksi TCP internal atau respons yang terbaca.

### 7. Kebijakan DigitalOcean lewat Intigriti, blind SSRF pingback tanpa dampak bisnis

Program DigitalOcean. Platform Intigriti, kasus kebijakan bukan report individual. URL https://bugbounty.fyi/programs/digitalocean Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diberi reward.

Alasan vendor diringkas: blind SSRF tanpa dampak bisnis terbukti, contohnya pingback, tidak diterima, program menyediakan endpoint sheriff internal untuk pembuktian dan melarang eksploitasi SSRF ke resource internal lain tanpa izin eksplisit.

Mirip pola blind SSRF callback.

Pelajaran batas: ikuti jalur pembuktian resmi program bila ada sheriff, dan jangan mengklaim metadata dari pingback.

## Tema 2. Posisi penyerang terlalu kuat atau konfigurasi memang membuka lokal

### 8. Nextcloud SMTP, SSRF hanya untuk admin tepercaya

Program Nextcloud. Platform HackerOne. URL https://hackerone.com/reports/222667 Tanggal 21 Apr 2017. Status akhir Informative.

Alasan triager diringkas: fungsi pengaturan server email hanya bisa diakses administrator yang dianggap tepercaya, admin juga bisa memasang app dari appstore sehingga bisa menjalankan kode apa pun, jadi ini bukan hal yang bisa dilindungi program.

Mirip pola fetch konfigurasi admin.

Pelajaran batas: SSRF yang butuh admin penuh yang sudah bisa eksekusi kode tidak menembus batas. Pengecualian yang masih hidup adalah instance cloud tempat admin tenant bukan admin host, dan itu harus dibuktikan.

### 9. Nextcloud Mail List Unsubscribe, flag konfigurasi memang mengizinkan server lokal

Program Nextcloud. Platform HackerOne. URL https://hexbrainai.com/report/2902856 Disclosed 23 Des 2025. Status akhir Informative.

Alasan triager diringkas: flag konfigurasi developer allow_local_remote_servers memang ada tepat untuk kasus mengizinkan server lokal, bila flag tidak dipasang atau false seperti seharusnya di produksi, SSRF tidak mungkin.

Mirip pola blind SSRF ke jaringan internal.

Pelajaran batas: prasyarat konfigurasi nondefault yang secara eksplisit membuka lokal membunuh klaim. Buktikan konfigurasi default atau produksi yang terdampak.

### 10. Kebijakan Braze, webhook localhost dikenal dan port scan tidak cukup

Program Braze. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/braze_inc/policy_versions?type=team&change=3757596 Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah duplikat untuk SSRF webhook ke 0.0.0.0 dan iterasi localhost lain.

Alasan vendor diringkas: SSRF webhook yang mencapai 0.0.0.0 sudah dikenal, untuk diterima peneliti harus menunjukkan bypass perlindungan dan akses host lain di jaringan internal selain localhost dan host kubernetes default, port scanning saja tidak cukup.

Mirip pola webhook SSRF dan self SSRF.

Pelajaran batas: mencapai localhost saja bisa dianggap known issue. Yang menaikkan nilai adalah host internal lain yang berdampak.

## Tema 3. Bukti ternyata bukan SSRF atau bukan internal

### 11. Mozilla Pocket getpocket saves, dugaan scan port internal ternyata caching

Program Mozilla. Platform HackerOne. URL https://hackerone.com/reports/2015554 Disclosed 12 Jan 2024. Status akhir Informative.

Alasan triager diringkas: sesudah konsultasi tim internal, temuan itu false positive, pernah dilaporkan empat tahun sebelumnya di platform lain dan diputuskan sebagai masalah caching, bukan SSRF.

Mirip pola blind SSRF oracle port internal.

Pelajaran batas: perbedaan respons dan timing bisa berasal dari cache. Oracle port butuh kontrol positif dan negatif yang mengunci penyebabnya ke koneksi internal.

### 12. Mozilla Hubs, IP yang bocor ternyata IP publik egress

Program Mozilla Hubs. Platform Bugzilla Mozilla direct. URL https://bugzilla.mozilla.org/show_bug.cgi?id=1777508 Tanggal tidak terbaca persis di sumber yang dibuka. Status akhir RESOLVED INVALID.

Alasan vendor diringkas: alamat yang diklaim IP internal ternyata IP publik, yaitu IP publik tempat Hubs memulai koneksi keluar ke internet saat mengambil resource.

Mirip pola SSRF ke host penyerang sendiri.

Pelajaran batas: callback dari IP egress publik membuktikan fetch, bukan posisi internal. Periksa kepemilikan dan sifat alamatnya sebelum mengklaim internal.

### 13. Kebijakan Bugcrowd VRT, SSRF eksternal turun ke P5

Program Bugcrowd sebagai platform. Platform Bugcrowd, kasus kebijakan bukan report individual. URL https://www.bugcrowd.com/blog/announcing-our-latest-vulnerability-rating-taxonomy-update/ Tanggal 27 Nov 2023. Status akhir yang dinyatakan kebijakan adalah P5 untuk SSRF eksternal dampak rendah.

Alasan vendor diringkas: kebanyakan SSRF eksternal tidak diterima pelanggan karena biasanya lahir dari fungsi yang memang dimaksudkan seperti webhook atau unduhan gambar, karena itu kategorinya diturunkan ke P5.

Mirip pola webhook dan image download eksternal.

Pelajaran batas: di Bugcrowd, SSRF eksternal hampir selalu informasional. Nilai ada di SSRF internal berdampak tinggi dan metadata.

## Tidak dihitung

Automattic blind SSRF url_info berakhir Informative di HackerOne, tetapi alasan triagernya tidak terbaca dari halaman yang dibuka, jadi tidak dihitung. Nextcloud public reference API SSRF berakhir Informative, alasan triagernya juga tidak terbaca, jadi tidak dihitung. Kasus JWKS fetcher berakhir Informative menurut writeup peneliti, tetapi nama programnya disembunyikan, jadi tidak dihitung sebagai kasus program. Kebijakan Mattermost tentang SSRF yang butuh admin sistem dan kebijakan Matomo tentang blind SSRF boolean dicari dan terbaca, tetapi tidak dimasukkan ke hitungan utama supaya tema admin dan blind tidak dobel, keduanya searah dengan kasus Nextcloud SMTP dan tema blind di atas.
