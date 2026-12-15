# Crypto dan token

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 36 report berbayar nominal jelas dari 21 program bernama plus 1 program YesWeHack yang namanya tidak disebut di writeupnya, dengan 12 pembanding negatif. Rincian lengkapnya ada di references/riset-crypto-token-berbayar-2026-12-15.md dan references/riset-crypto-token-negatif-2026-12-15.md.

Sumber kelas: https://bugbounty.wiki/class/crypto

Syarat kuat pembuka. Crypto dan token yang dibayar hampir selalu menunjukkan batas kriptografi benar benar ditembus, yaitu token palsu diterima server, sesi dipalsukan dengan kunci lemah atau bocor, plaintext terpulihkan lewat oracle, ciphertext diubah menjadi plaintext pilihan, atau kunci diarahkan ke pemilik yang salah. Nama algoritma lemah, daftar cipher dari scanner, string mirip kunci di JavaScript publik, dan perbandingan tidak konstan pada nilai publik adalah sinyal awal, bukan dampak. Bila hasil akhirnya auth bypass atau RCE tetapi mekanisme utamanya kripto atau token, reportnya tetap di file ini dan silangnya disebut.

## Kartu 1. JWT dan tanda tangan tidak diverifikasi atau binding algoritmanya salah

Bukti: 7 report, 6 program. Microsoft, Nextcloud, 8x8, Atlassian-Built Apps, RubyGems, dan Eternal. Nominal jelas yang terbaca 100 dolar AS sampai 5.000 dolar AS.

Report yang dibaca:

1. Microsoft Titan, 5.000 dolar AS. Isi JWT divalidasi, tanda tangannya tidak, token admin tanpa tanda tangan sah memberi akses admin. https://securityboulevard.com/2026/10/teen-scores-5k-bounty-for-jwt-flaw-in-microsoft-titan-analytics-service/
2. Nextcloud ID4me, 2.500 dolar AS. Tanda tangan JWT tidak diverifikasi, otoritas jahat bisa mengaku sebagai pengguna mana pun. https://hackerone.com/reports/3489490
3. 8x8 API v1, 1.337 dolar AS. Verifier tidak mengunci RS256, token HS256 dengan public key RSA sebagai secret HMAC diterima endpoint baca. https://hackerone.com/reports/3800870
4. RubyGems, 1.000 dolar AS. Entri arsip ganda membuat yang diverifikasi berbeda dari yang dipasang. https://hackerone.com/reports/275269
5. Atlassian-Built Apps, 900 dolar AS. Bypass verifikasi tanda tangan request Slack pada integrasi Jira. https://bugbounty.wiki/r/atlassianapps-signature-verification-bypass-from-slack-allows-unlimited-operations
6. Nextcloud ID4ME, 750 dolar AS. Tanda tangan dan expiration token tidak divalidasi. https://hackerone.com/reports/1878391
7. Eternal, 100 dolar AS. Length extension MD5 secret prefix menjadi injeksi HTML, script tidak terbukti. https://hackerone.com/reports/251572

Root cause: verifier mempercaya isi token atau request tanpa membuktikan tanda tangan, membiarkan token memilih algoritma, atau memverifikasi objek yang berbeda dari objek yang dipakai.

Posisi penyerang: pihak luar yang mengirim token identitas palsu, pengguna yang mengetahui public key, pembuat paket jahat, dan pihak yang meniru webhook integrasi.

Batas keamanan yang ditembus: dari klaim identitas dan isi yang dibuat penyerang menjadi identitas, operasi, dan isi paket yang dipercaya server. Silangnya auth bypass, inti tembusnya verifikasi tanda tangan.

Bentuk bukti yang dibayar: token palsu diterima dan memberi akses atau data akun tes lain, kontrol negatif token rusak ditolak, dan fix yang mengunci algoritma atau memverifikasi tanda tangan. 8x8 tetap dibayar walau dampaknya hanya baca dan butuh identifier target serta sesi aktif.

Batas versi yang cuma dihargai rendah atau informasional: JWT tidak diverifikasi yang sudah dinyatakan known issue seperti kebijakan VRT di Intigriti, klaim alg none tanpa token palsu yang diterima, dan tanda tangan webhook yang hanya ditunjukkan formatnya tanpa operasi yang jalan.

Daftar cek varian:

1. Ubah payload token tanpa mengubah tanda tangan dan lihat apakah diterima.
2. Kosongkan tanda tangan dan coba alg none pada endpoint yang sama.
3. Coba algorithm confusion RS256 ke HS256 memakai public key sebagai secret HMAC.
4. Coba token kedaluwarsa, audience salah, dan issuer salah satu per satu.
5. Pada webhook, ubah body sesudah tanda tangan dibuat dan kirim ulang.
6. Pada paket bertanda tangan, cari perbedaan parser antara verifikasi dan instalasi, termasuk entri ganda.
7. Catat kontrol negatifnya, token rusak harus ditolak sebelum token palsu diterima.

## Kartu 2. Kunci penanda tangan lemah, default, konstan, atau bocor dan dipakai

Bukti: 7 report, 7 entri program. Google, Urban Company, program YesWeHack tanpa nama, Slack, Flickr, Kubernetes, dan Ian Dunn. Nominal jelas yang terbaca 25 dolar AS sampai 90.000 dolar AS.

Report yang dibaca:

1. Google DevSite, 90.000 dolar AS. Secret OAuth di cookie sesi adalah SECRET_KEY Flask, sesi palsu berujung eksekusi yang dibuktikan lewat jeda waktu. https://news.1881.is/article/102722
2. Slack DTLS, 2.000 dolar AS. Private key sesi media berada di domain publik. https://hackerone.com/reports/531032
3. Urban Company, 1.500 dolar AS. Kunci sesi Flask lemah memalsukan token reset admin. https://bugbounty.wiki/r/urbancompany-critical-full-compromise-of-jarvis-new-urbanclap-com-via-weak-session
4. Program YesWeHack tanpa nama, 1.500 dolar AS. Secret JWT adalah kata default, token UserId akun tes kedua dipalsukan. https://medium.com/@yOnly_/my-first-bug-bounty-finding-was-critical-exploiting-a-weak-jwt-secret-for-account-takeover-dd56a07b5c92
5. Flickr, 479 dolar AS. Cookie signing rusak di dagobah.flickr.com. https://hackerone.com/reports/1440290
6. Kubernetes elections, 250 dolar AS. Secret sesi Flask lemah dan bisa ditebak. https://hackerone.com/reports/1387366
7. Ian Dunn, 25 dolar AS. cache_page_secret konstan di regolith. https://hackerone.com/reports/185914

Root cause: kunci yang menjadi akar kepercayaan sesi atau token bisa ditebak, sama untuk semua instalasi, atau bocor ke pihak yang tidak berhak, dan server tetap mempercaya hasil tanda tangannya.

Posisi penyerang: anonim yang meminta cookie, pengguna biasa dengan akun sendiri, dan pihak yang membaca kode atau bundle publik.

Batas keamanan yang ditembus: dari pihak luar menjadi pembuat sesi, token reset, dan token identitas yang sah. Silangnya auth bypass dan RCE pada DevSite, inti tembusnya kunci tanda tangan.

Bentuk bukti yang dibayar: tanda tangan dihitung ulang dan cocok, sesi atau token palsu diterima, dan dampaknya ditunjukkan pada akun tes sendiri atau jeda waktu terkontrol. Nominalnya jatuh tajam bila kuncinya hanya konstan di fitur kecil seperti Ian Dunn 25 dolar AS.

Batas versi yang cuma dihargai rendah atau informasional: string mirip kunci di JavaScript publik tanpa bukti dipakai seperti Reddit Duplicate, private key contoh dan DRM key known issue seperti kebijakan Netflix, dan secret yang hanya terlihat mirip rahasia tanpa token palsu yang diterima.

Daftar cek varian:

1. Decode cookie sesi dan cari secret di dalam payload yang hanya ditandatangani.
2. Uji secret default dan kata umum pada JWT HS256 secara offline dari token sendiri.
3. Cari secret konstan di kode dan buktikan fitur produksinya memakai secret itu.
4. Periksa kunci yang sama dipakai untuk dua tujuan, misalnya OAuth dan sesi.
5. Palsukan token akun tes kedua milik sendiri, jangan akun orang lain.
6. Catat apakah kunci yang sama berlaku lintas host atau tenant.

## Kartu 3. Enkripsi tanpa autentikasi, mode salah, malleability, dan padding oracle

Bukti: 6 report, 6 program. Microsoft, Internet Bug Bounty, Phabricator, Uber, ownCloud, dan X. Nominal jelas yang terbaca 140 dolar AS sampai 5.000 dolar AS.

Report yang dibaca:

1. Microsoft Office 365 Message Encryption, 5.000 dolar AS. Mode ECB membocorkan pola plaintext email, dibayar lalu disengketakan vendor. https://malware.news/t/microsoft-disputes-report-on-office-365-message-encryption-issue-after-awarding-bug-bounty/64191
2. Internet Bug Bounty padding oracle, 2.500 dolar AS. Pemeriksaan MAC AES NI memberi oracle dekripsi trafik CBC. https://hackerone.com/reports/136986
3. Phabricator, 750 dolar AS. AES CBC tanpa integritas pada penyimpanan file memberi padding oracle. https://hackerone.com/reports/216746
4. Uber, 500 dolar AS. CBC cut and paste mengubah tujuan redirect, XSS tidak terbukti. https://hackerone.com/reports/126203
5. ownCloud, 350 dolar AS. AES CFB tanpa integritas diubah admin storage. https://hackerone.com/reports/108082
6. X, 140 dolar AS. POODLE SSLv3 pada host Twitter. https://hackerone.com/reports/41240

Root cause: enkripsi dipakai tanpa autentikasi integritas, mode membocorkan pola blok yang sama, atau pesan error dan timing memberi oracle padding.

Posisi penyerang: pihak tengah pada trafik, pemegang ciphertext, dan admin storage yang tidak berhak mengubah isi.

Batas keamanan yang ditembus: kerahasiaan plaintext dan integritas isi terenkripsi.

Bentuk bukti yang dibayar: plaintext atau pola isi terpulihkan, ciphertext diubah menjadi tujuan atau isi pilihan, dan oracle ditunjukkan berulang. Uber dibayar pada redirect eksternal yang terbukti, bukan klaim XSS lanjutannya.

Batas versi yang cuma dihargai rendah atau informasional: daftar cipher lemah dan padding oracle dari scanner tanpa dampak seperti pengecualian Afterpay dan Airwallex, cipher lemah di situs marketing tanpa data non publik seperti Worklytics, dan mode ECB yang disengketakan vendor sesudah dibayar seperti Microsoft.

Daftar cek varian:

1. Cari ciphertext yang bisa diubah dan lihat apakah plaintext berubah terprediksi.
2. Uji blok berulang pada ECB dengan plaintext buatan sendiri.
3. Uji oracle padding dengan pasangan ciphertext valid dan rusak yang kontras.
4. Periksa apakah MAC diverifikasi sebelum dekripsi atau sesudahnya.
5. Uji cut and paste blok CBC pada field terenkripsi seperti redirect dan identifier.
6. Pisahkan dampak yang terbukti dari klaim lanjutan yang belum ditunjukkan.

## Kartu 4. Randomness, panjang secret, pemakaian ulang, dan siklus hidup token lemah

Bukti: 6 report, 6 program. Internet Bug Bounty, Swisscom, Sorare, Phabricator, Cloudflare, dan Nextcloud. Nominal jelas yang terbaca 100 dolar AS sampai 4.000 dolar AS, Swisscom CHF 3.750.

Report yang dibaca:

1. Internet Bug Bounty WebCrypto, 4.000 dolar AS. Kegagalan entropi tidak diperiksa saat keygen. https://hackerone.com/reports/1888803
2. Swisscom MyCloud Safe, CHF 750 plus CHF 3.000. Reset tidak merotasi private key dan kode recovery tidak dikonsumsi sampai akhir. https://bugbounty.wiki/r/swisscom-hacking-swisscoms-end-to-end-encrypted-cloud-storage-for-4-000
3. Sorare, 300 dolar AS. Digit token konfirmasi diubah tetap mengautentikasi akun tes. https://hackerone.com/reports/1817214
4. Phabricator, 300 dolar AS. Kunci TOTP lebih pendek dari rekomendasi RFC 4226. https://hackerone.com/reports/435648
5. Cloudflare, 250 dolar AS. JWT Sign in with Apple berumur panjang dan tidak bisa dicabut. https://hackerone.com/reports/1593413
6. Nextcloud, 100 dolar AS. Token peserta proposal tidak cukup acak. https://hackerone.com/reports/3385434

Root cause: token dan kunci dibuat dengan entropi atau panjang yang kurang, tidak dikonsumsi atau dicabut pada waktunya, dan tidak dirotasi saat kredensial berubah.

Posisi penyerang: pihak luar yang menebak token, pemegang token lama, dan pihak yang menguasai jalur reset akun tes.

Batas keamanan yang ditembus: bukti kepemilikan email, hak ikut proposal, faktor kedua, dan durasi sesi sesudah kebocoran.

Bentuk bukti yang dibayar: token tebakan atau token ubahan diterima, kode recovery membuka tanpa terkonsumsi, dan token lama tetap bekerja sesudah seharusnya mati. Phabricator dan Cloudflare menunjukkan versi panjang secret dan umur token saja dihargai rendah, 300 dan 250 dolar AS.

Batas versi yang cuma dihargai rendah atau informasional: token reset bocor lewat Referer tanpa bukti masih bisa dipakai seperti Liberapay Informative, kebocoran token yang duplikat seperti UPchieve, dan kebijakan expiration sesi yang dinyatakan non qualifying seperti YesWeHack.

Daftar cek varian:

1. Kumpulkan token sendiri berurutan dan periksa pola serta ruang tebaknya.
2. Ubah satu digit token konfirmasi akun tes sendiri dan lihat apakah diterima.
3. Pakai ulang token sesudah berhasil dipakai, sesudah reset, dan sesudah logout.
4. Periksa apakah reset password merotasi kunci dan mencabut sesi lama.
5. Periksa panjang dan entropi secret TOTP yang dibuat server.
6. Catat umur token dan apakah ada jalur pencabutan yang bekerja.

## Kartu 5. Binding public key, sertifikat, dan pertukaran kunci tidak diverifikasi

Bukti: 6 report, 3 program. Nextcloud, Internet Bug Bounty, dan Slack. Nominal jelas yang terbaca 250 dolar AS sampai 2.500 dolar AS. Tiga report Nextcloud berasal dari program yang sama, independensinya ditopang Internet Bug Bounty dan Slack.

Report yang dibaca:

1. Internet Bug Bounty DH subgroup kecil, 2.500 dolar AS. Parameter bukan safe prime dan eksponen dipakai ulang memulihkan kunci. https://hackerone.com/reports/113288
2. Slack DTLS, 2.000 dolar AS. Private key publik merusak binding sesi media. https://hackerone.com/reports/531032
3. Nextcloud enkripsi ujung ke ujung, 1.500 dolar AS. Public key penerima tidak diverifikasi dengan benar. https://hackerone.com/reports/1189162
4. Internet Bug Bounty JWE invalid curve, 1.000 dolar AS. Titik kurva tidak valid tidak ditolak. https://hackerone.com/reports/213437
5. Nextcloud desktop, 1.000 dolar AS. Sertifikat bertanda tangan tidak diverifikasi client. https://hackerone.com/reports/1679267
6. Nextcloud client, 250 dolar AS. Public key server tidak diverifikasi. https://hackerone.com/reports/1192470

Root cause: kunci publik, sertifikat, dan parameter pertukaran diterima tanpa mengikatnya ke pemilik, kurva, atau grup yang sah.

Posisi penyerang: pihak tengah yang mengganti kunci, pihak yang memberi parameter DH atau titik kurva jahat, dan pihak yang mengetahui private key publik.

Batas keamanan yang ditembus: enkripsi diarahkan ke kunci penyerang dan kunci privat korban terpulihkan.

Bentuk bukti yang dibayar: kunci pengganti diterima client, parameter jahat memulihkan kunci, dan advisory atau fix di hulu. Nominalnya lebih kecil dari kartu token palsu karena prasyarat posisi tengahnya lebih berat.

Batas versi yang cuma dihargai rendah atau informasional: validasi sertifikat TLS dari scanner tanpa penyamaran yang terbukti, public key yang memang publik dilaporkan sebagai bocor, dan parameter lemah pada aset yang tidak dipakai program.

Daftar cek varian:

1. Ganti public key penerima di respons server dan lihat apakah client memperingatkan.
2. Kirim sertifikat kunci dengan tanda tangan rusak dan bandingkan respons client.
3. Uji parameter DH bukan safe prime pada library yang dipakai program.
4. Uji titik kurva tidak valid pada endpoint JWE dan ECDH.
5. Periksa apakah private key pasangan public key yang dipercaya tersebar publik.
6. Catat posisi yang dibutuhkan, pihak tengah penuh atau cukup respons server yang diubah.

## Pola cadangan

Pola berikut lemah dan tidak dibuat kartu kuat. Timing dan implementasi primitif lemah sebagai kartu tersendiri, buktinya Marvin Attack 2.540 dolar AS, BN_mod_exp 1.000 dolar AS, Node.js integrity digest 1.270 dolar AS, DiffieHellman 1.800 dolar AS, dan Whisper CCS 10 dolar AS, tetapi mekanismenya terlalu beragam dan dua kasus timing negatif menunjukkan gerbangnya ketat, jadi pola ini lemah. Validasi sertifikat TLS murni lemah, banyak reportnya scanner dan pengecualian kebijakan. Nama hash MD5 dan SHA1 saja lemah tanpa tanda tangan palsu atau plaintext terpulihkan, Eternal dibayar karena length extensionnya bekerja. Panjang secret TOTP saja lemah, Phabricator hanya 300 dolar AS. Umur token panjang saja lemah, Cloudflare hanya 250 dolar AS. CVE library kripto pada aset yang tidak terbukti dipakai program lemah, Whisper hanya 10 dolar AS.

## Batas negatif yang mengikat semua kartu

Scanner, nama algoritma, dan daftar cipher bukan dampak, Afterpay, Airwallex, dan Worklytics menyatakannya eksplisit. Timing hanya berharga bila nilai yang dibandingkan rahasia dan rahasianya terpulihkan, curl N/A dan Ian Dunn Informative adalah batasnya. String mirip kunci belum tentu kunci yang dipakai, Reddit Duplicate dan known issue Netflix adalah batasnya. Token bocor belum tentu masih hidup dan belum tentu novelty, Liberapay Informative dan UPchieve Duplicate adalah batasnya. Mekanisme kuat pun mati bila sudah known issue, VRT di Intigriti adalah batasnya. Flaw hipotetis dan best practice tanpa PoC dinyatakan non qualifying oleh YesWeHack.

## Ringkasan hitungan kelas

36 report berbayar nominal jelas, 21 program bernama plus 1 program YesWeHack tanpa nama, 12 pembanding negatif. Sebaran platform HackerOne 30, Microsoft MSRC 2, Google VRP 1, YesWeHack 1, Bugcrowd 1, Swisscom direct 1, Intigriti 0 terhitung. Lima kartu kuat, jumlah report per kartu 7, 7, 6, 6, dan 6. Report boleh muncul di lebih dari satu kartu bila mekanismenya memang menyilang, Slack DTLS muncul di kartu 2 dan kartu 5.
