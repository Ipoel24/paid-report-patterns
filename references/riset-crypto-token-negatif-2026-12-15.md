# Riset pembanding negatif crypto dan token

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di crypto-token.md.

Hasil utama 12 kasus negatif dengan alasan triager atau kebijakan program yang terbaca dari sumber yang dibuka. Rinciannya 6 kasus report individual atau keputusan report, yaitu Ian Dunn, Legal Robot, Reddit, curl, Liberapay, dan UPchieve, plus 6 kasus kebijakan program yang menyatakan batas penolakannya secara eksplisit, dari Afterpay lewat Bugcrowd, VRT lewat Intigriti, Netflix, Worklytics, YesWeHack, dan Airwallex direct. Kasus kebijakan ditandai jelas sebagai kasus kebijakan bukan report individual, supaya tidak tercampur hitungannya. Intigriti untuk report negatif individual tidak menghasilkan alasan triager yang terbaca, jadi Intigriti hanya masuk lewat kasus kebijakan VRT. Google VRP dan Microsoft MSRC juga tidak menghasilkan kasus negatif crypto dan token individual yang alasannya terbaca di riset ini.

## Tema 1. Nama algoritma dan scanner saja bukan tembus kripto

### 1. Legal Robot, klaim kriptografi password lemah berakhir Informative

Program Legal Robot. Platform HackerOne. URL https://hackerone.com/reports/260689 Tanggal disclosed 21 Agu 2017. Status akhir Informative.

Alasan triager diringkas: klaimnya bertumpu pada nama SHA256 yang terlihat di request dan hasil alat online untuk password peneliti sendiri, tanpa menunjukkan password pihak lain terambil atau hash tersimpan bisa dibalik. Program menutupnya Informative.

Mirip pola secret token dan hash lemah.

Pelajaran batas: menyebut nama hash dan mendekode nilai sendiri bukan bukti. Versi berbayar menunjukkan secret pihak lain terambil, token palsu diterima, atau plaintext terpulihkan.

### 2. Kebijakan Afterpay lewat Bugcrowd, isu TLS tanpa dampak tidak diterima

Program Afterpay. Platform Bugcrowd, kasus kebijakan bukan report individual. URL https://bugcrowd.com/engagements/afterpay Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diterima.

Alasan vendor diringkas: isu SSL dan TLS tanpa dampak yang bisa ditunjukkan dikecualikan, termasuk cipher suite lemah, padding oracle, dan forward secrecy yang tidak aktif. Kerentanan library yang diketahui juga butuh bukti bisa dieksploitasi.

Mirip pola padding oracle dan mode enkripsi salah.

Pelajaran batas: padding oracle yang dibayar menunjukkan oracle bekerja pada aset program dan plaintext atau cookie terpulihkan. Daftar cipher dari scanner saja masuk pengecualian ini.

### 3. Kebijakan Airwallex direct, serangan SSL klasik dikecualikan

Program Airwallex. Platform direct, kasus kebijakan bukan report individual. URL https://help.airwallex.com/hc/en-gb/articles/900004502526-Bug-Bounty-Program-Rules Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah dikecualikan dari bounty.

Alasan vendor diringkas: isu SSL dan TLS dikecualikan, termasuk BEAST, BREACH, renegotiation, forward secrecy yang tidak aktif, dan cipher suite lemah.

Mirip pola padding oracle protokol lama.

Pelajaran batas: nama serangan protokol lama tidak cukup. Di program seperti ini reportnya harus keluar dari kategori pengecualian dengan dampak nyata pada data program, atau tidak usah disubmit.

### 4. Kebijakan Worklytics, cipher lemah di situs marketing diterima risikonya

Program Worklytics. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/worklytics Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah scope exclusion.

Alasan vendor diringkas: SWEET32 dan cipher lemah di worklytics.co diketahui dan risikonya diterima karena situs marketing itu tidak menyajikan informasi non publik. Report TLS diminta fokus ke domain aplikasi yang menyajikan data pelanggan.

Mirip pola cipher lemah dan mode salah.

Pelajaran batas: aset menentukan harga. Cipher yang sama di domain aplikasi berisi data pelanggan bisa dinilai, di situs marketing tanpa data non publik sudah dinyatakan diterima risikonya.

## Tema 2. Timing tanpa rahasia yang terambil

### 5. Ian Dunn, timing attack Google Authenticator berakhir Informative

Program Ian Dunn. Platform HackerOne. URL https://hackerone.com/reports/277534 Tanggal disclosed 29 Okt 2017. Status akhir Informative, nominal 25 dolar AS tampil di daftar disclosed walau statusnya Informative.

Alasan triager diringkas dari status dan isi report yang dibuka: perbandingan hash application password tidak konstan waktu dan kecocokan melewati pemeriksaan OTP, tetapi report ditutup Informative, bukan diterima sebagai tembus penuh.

Mirip pola timing oracle dan perbandingan rahasia.

Pelajaran batas: kode perbandingan yang tidak konstan saja lemah. Versi berbayar menunjukkan sinyal timing terukur berulang dan rahasia atau plaintext benar benar terpulihkan, seperti Marvin Attack.

### 6. curl, timing pada nama algoritma publik berakhir N/A

Program curl. Platform HackerOne. URL https://hackerone.com/reports/3346118 Tanggal disclosed 18 Sep 2025. Status akhir N/A.

Alasan maintainer diringkas: yang dibandingkan adalah nama algoritma dari header WWW Authenticate yang dikirim plaintext, jadi perbedaan timing tidak membocorkan rahasia apa pun. Report ini juga masuk daftar report slop maintainer curl.

Mirip pola timing oracle.

Pelajaran batas: timing hanya berharga bila nilai yang dibandingkan rahasia. Membandingkan nilai publik dengan strcmp bukan kerentanan, seberapa pun tidak konstannya.

## Tema 3. Kunci terlihat belum tentu kunci rahasia yang dipakai

### 7. Reddit, hard coded cryptographic key berakhir Duplicate

Program Reddit. Platform HackerOne. URL https://hackerone.com/reports/2353237 Tanggal disclosed 6 Feb 2024. Status akhir Duplicate.

Alasan triager diringkas dari status dan isi report yang dibuka: nilai mirip kredensial payment di bundle JavaScript publik dilaporkan sebagai kunci rahasia, tetapi report ditutup Duplicate dan tidak menunjukkan nilai itu bisa dipakai untuk akses atau pembayaran tidak sah.

Mirip pola kunci bocor yang dipakai.

Pelajaran batas: string mirip kunci di JavaScript publik sering memang identifier publik payment. Versi berbayar membuktikan kunci itu menandatangani, mendekripsi, atau membuka sesi nyata, seperti DevSite dan Slack.

### 8. Kebijakan Netflix, DRM key dan private key contoh adalah known issue

Program Netflix. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/netflix Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Duplicate untuk known issue.

Alasan vendor diringkas: aset S3 publik dan hardcoded DRM key sudah dilacak, dan kredensial hardcoded di kode contoh atau tes publik termasuk sample private key juga known issue. Report yang cocok dengan pola itu akan ditutup Duplicate kecuali dampaknya benar benar berbeda.

Mirip pola kunci bocor dan secret konstan.

Pelajaran batas: kunci contoh dan kunci yang sudah dilacak tidak dibayar lagi. Yang dibayar adalah kunci produksi yang terbukti dipakai dan dampaknya berbeda dari yang sudah di file program.

### 9. Kebijakan YesWeHack, flaw hipotetis dan best practice tanpa PoC tidak qualifying

Program YesWeHack. Platform YesWeHack, kasus kebijakan bukan report individual. URL https://yeswehack.com/programs/yes-we-hack Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah non qualifying.

Alasan vendor diringkas: flaw hipotetis atau best practice tanpa PoC yang bisa dieksploitasi tidak qualifying, begitu juga isu sertifikat TLS, kebijakan expiration sesi, dan token reset password yang bocor ke situs pihak ketiga tepercaya lewat Referer.

Mirip pola semua kartu crypto dan token.

Pelajaran batas: kebijakan ini merangkum gerbang kelas ini. Tanpa PoC yang menembus batas, temuan kripto berhenti sebagai best practice.

## Tema 4. Token bocor dan known issue tanpa batas baru

### 10. Liberapay, token reset bocor lewat Referer berakhir Informative

Program Liberapay. Platform HackerOne. URL https://hackerone.com/reports/2133308 Tanggal disclosed 23 Nov 2023. Status akhir Informative.

Alasan triager diringkas dari status dan isi report yang dibuka: token reset terlihat di header Referer saat navigasi dari halaman reset, tetapi report ditutup Informative dan konfirmasi dampaknya terbatas.

Mirip pola token recovery dan siklus hidup token.

Pelajaran batas: token yang terlihat bocor belum tentu dibayar. Versi berbayar menunjukkan token itu masih hidup, bisa dipakai pihak penerima, dan benar benar mengambil alih akun tes kedua.

### 11. UPchieve, token reset bocor ke analytics berakhir Duplicate

Program UPchieve. Platform HackerOne. URL https://hackerone.com/reports/1354437 Tanggal disclosed 26 Mar 2022. Status akhir Duplicate.

Alasan triager diringkas dari status dan isi report yang dibuka: tautan reset password terkirim ke request Google Analytics, tetapi report ditutup Duplicate karena pola yang sama sudah dilaporkan lebih dulu.

Mirip pola token recovery bocor.

Pelajaran batas: kebocoran token lewat pihak ketiga adalah kelas yang ramai dan cepat duplikat. Novelty dan bukti token masih bisa dipakai menentukan, bukan sekadar token terlihat di request pihak ketiga.

### 12. Kebijakan VRT lewat Intigriti, JWT chat tidak diverifikasi adalah known issue

Program VRT. Platform Intigriti, kasus kebijakan bukan report individual. URL https://app.intigriti.com/programs/vrtnv/vrtnv/detail Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope sementara untuk known issue itu.

Alasan vendor diringkas: JWT chat yang tidak diverifikasi kriptografis di server, token akses di body request, dan kelemahan autentikasi serta secrets management di API messaging dan chat dinyatakan known issue yang sedang diremediasi dan sementara out of scope.

Mirip pola JWT tanpa verifikasi tanda tangan.

Pelajaran batas: mekanisme sekuat JWT tanpa verifikasi pun tidak dibayar bila program sudah menyatakannya known issue. Cek daftar known issue sebelum menghabiskan waktu membuktikan ulang.

## Tidak dihitung

Sengketa Microsoft soal Office 365 Message Encryption tidak dihitung di file ini karena reportnya dibayar 5.000 dolar AS, jadi dicatat di file berbayar sebagai berbayar dengan sengketa vendor. Klaim TabCode soal token reset bisa ditebak tidak dihitung karena sumber yang terbaca hanya ringkasan sekunder dan status akhirnya tidak terverifikasi dari report asli. Report timing HackerOne 348168 tidak dihitung terpisah karena temanya sama dengan dua kasus timing di atas dan alasan triagernya tidak terbaca lebih jelas dari keduanya.
