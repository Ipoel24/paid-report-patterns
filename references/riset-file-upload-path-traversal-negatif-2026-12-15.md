# Riset pembanding negatif file upload dan path traversal, 15 Des 2026

Hasil utamanya 11 kasus negatif yang alasan triager atau vendornya terbaca. Rinciannya 5 report individual dan 6 kasus kebijakan program. Kasus kebijakan ditandai jelas supaya tidak tercampur dengan vonis report individual. Tema besarnya konsisten, file diterima saja tidak cukup, traversal nyata saja tidak cukup, dan patch keluar saja tidak menjamin bounty. Yang menentukan adalah bukti file ada dan bisa dijangkau, dampak ke pihak lain, prasyarat yang masuk akal menurut aturan program, dan apakah mekanisme yang sama sudah dilaporkan.

## Tema 1. Traversal nyata tetapi prasyaratnya dikecualikan program

### 1. Cloud storage Android di YesWeHack, traversal dikonfirmasi lalu informative

Program cloud storage Android, nama program tidak diungkap pada writeup. Platform YesWeHack.
URL https://bugbounty.wiki/r/writeups-i-found-a-real-path-traversal-worth-600-they-called-it-informative-bec
Status akhir informative, tidak dibayar. Tabel program menyebut Medium 600 euro.

Activity Save External Files yang diekspor menerima nama file dari ContentProvider aplikasi lain dan memakainya langsung pada konstruktor File. Nama berisi traversal menulis file keluar folder shared ke folder files privat aplikasi. Tim program mengakui traversal nyata dan bersih, lalu menutup informative karena eksploitasi butuh aplikasi pihak ketiga jahat terpasang, yang dikecualikan ketentuan mobile program itu.
Mirip pola nama file dari pihak lain menentukan lokasi tulis. Pelajaran batasnya, cek klausul aplikasi jahat, root, dan interaksi pengguna sebelum menghabiskan waktu membuktikan traversal mobile. Bukti mekanisme kalah oleh prasyarat yang dilarang aturan.

## Tema 2. Duplikat mekanisme dan patch yang belum menutup varian

### 2. path sanitizer npm di YesWeHack Pwn for Fun, report awal duplikat

Program Pwn for Fun, paket path sanitizer. Platform YesWeHack.
URL https://bugbounty.wiki/r/writeups-pwn-for-fun-npm-path-sanitizer
Status akhir report awal duplikat. Payout report awal tidak terbaca dan memang tidak dibayar sebagai duplikat.

Sanitizer memeriksa traversal sebelum trim terakhir. Spasi di depan menyembunyikan segmen titik titik dari regex berjangkar, lalu trim membuka traversal sesudah semua cek selesai. Report awal ditutup duplikat. Patch pertama menambah trim di awal tetapi membiarkan trim akhir, sehingga varian baru tetap lolos dan peneliti melaporkannya lagi.
Mirip pola parser dan urutan transformasi. Pelajaran batasnya, duplikat menutup report pertama walau mekanismenya benar. Nilai tersisa ada pada bypass patch yang dibuktikan sesudah fix, bukan mengulang payload lama.

### 3. Microsoft PowerShell CAB extraction, perilaku dikonfirmasi dan patch keluar tetapi duplikat

Program Microsoft MSRC, komponen PowerShell. Platform Microsoft.
URL https://medium.com/@sidhantchaurasiya12/when-a-security-fix-misses-an-extraction-path-investigating-a-powershell-windows-cab-path-02369e81239a
Status akhir duplikat, tidak qualify bounty. Writeup terbit 26 Nov 2026.

Jalur ekstraksi CAB native lewat callback FDI tidak memberi jaminan containment yang sama dengan jalur ZIP terkelola. Nama entri arsip memengaruhi folder tujuan tanpa validasi path akhir yang setara. Microsoft mengonfirmasi perilaku, merilis fix, dan memberi acknowledgement, tetapi submission ditutup duplikat karena peneliti lain sudah melaporkan isu yang sama.
Mirip pola arsip dan ekstraksi. Pelajaran batasnya, incomplete fix dan jalur ekstraksi kedua memang lane yang benar, tetapi risiko duplikatnya tinggi pada komponen yang pernah kena CVE traversal. Cek advisory dan riwayat fix sebelum menulis report panjang.

## Tema 3. File aktif berjalan tetapi dampak ke pengguna lain tidak terbukti

### 4. Swisscom, SVG upload berjalan di subdomain tepercaya lalu Not Applicable

Program Swisscom, nama target diredaksi pada writeup. Platform tidak terbaca.
URL https://bugbounty.wiki/r/writeups-when-alert-document-cookie-on-a-first-party-subdomain-still-gets-marke
Status akhir Not Applicable, tidak dibayar.

Form gambar profil menyatakan hanya PNG, JPEG, dan WebP, tetapi SVG berisi script diterima dan disajikan dari subdomain perusahaan. Membuka file itu menjalankan script dan menampilkan cookie tanpa HttpOnly. Triage menutupnya karena perilaku sudah diketahui dan script hanya terbukti berjalan saat peneliti membuka file mentah di tab baru pada akunnya sendiri, tanpa dampak ke pengguna lain yang terbukti. Banding dengan video tetap ditolak.
Mirip pola file aktif disajikan dari origin tepercaya. Pelajaran batasnya, alert cookie di akun sendiri belum cukup. Buktikan file mencapai akun kedua, dirender untuk korban, atau dipakai dalam alur nyata program.

## Tema 4. Patch dan CVE keluar tetapi bounty di luar scope

### 5. Microsoft Visual Studio Copilot, bypass validasi path dipatch tetapi bounty nol

Program Microsoft MSRC, Visual Studio dan SSMS Copilot. Platform Microsoft.
URL https://secjuice.com/a-single-dot-let-copilot-rewrite-its-own-rules-in-visual-studio/
Status akhir di luar scope bounty, dibayar nol. Fix dan CVE-2026-103572 keluar 13 Okt 2026.

Cek nama file terlarang memakai perbandingan string. Nama yang sama dengan titik di akhir lolos cek, lalu Windows membuang titik itu saat menulis sehingga file konfigurasi terlindungi tetap berubah. Jalur traversal keluar folder Extensions juga dilaporkan. Microsoft mengonfirmasi dan mempatch, tetapi memutuskan isu di luar scope bounty dan tidak membayar.
Mirip pola parser path dan nama file. Pelajaran batasnya, severity dan patch tidak sama dengan eligibility. Pada program vendor besar, cek kategori produk dan agen yang benar benar masuk tabel bounty sebelum menganggap bypass guardrail pasti dibayar.

## Tema 5. Kebijakan program menolak upload tanpa bukti keberadaan dan dampak

Kasus pada tema ini adalah kebijakan program, bukan vonis report individual. Semuanya dibaca langsung dari halaman program atau kebijakan resmi program.

### 6. Canada Post di Intigriti, upload arbitrer tanpa bukti file ada tidak diterima

Program Canada Post Responsible Disclosure. Platform Intigriti. Jenis kasus kebijakan program.
URL https://app.intigriti.com/programs/innovapost/innovapost/detail
Status kebijakan tidak menerima submission arbitrary file upload without proof of the existence of the uploaded file.

Halaman yang sama menaruh file inclusion file sistem dan file berisi kredensial sebagai prioritas, tetapi upload tanpa bukti keberadaan file masuk daftar tidak diterima. Pelajaran batasnya, respons upload sukses belum cukup. Tunjukkan file tersimpan, bisa dijangkau, dan berdampak.

### 7. EPAM di Bugcrowd, upload tanpa dampak keamanan terbukti di luar scope

Program EPAM Systems Managed Bug Bounty. Platform Bugcrowd. Jenis kasus kebijakan program.
URL https://bugcrowd.com/engagements/epam-mbb-og
Status kebijakan unrestricted file uploads yang tidak menunjukkan dampak keamanan masuk out of scope.

Program ini justru mencantumkan path traversal dan kemampuan membaca file server atau menjalankan perintah sebagai fokus. Yang ditolak adalah upload yang berhenti di penerimaan file. Pelajaran batasnya, sambungkan upload ke eksekusi, pembacaan file, XSS tersimpan ke pengguna lain, atau overwrite yang terbukti.

### 8. Ivanti di Bugcrowd, upload yang hanya mengonsumsi resource di luar scope

Program Ivanti Bug Bounty. Platform Bugcrowd. Jenis kasus kebijakan program.
URL https://www.ivanti.com/support/bug-bounty-program-policy
Status kebijakan unrestricted file uploads with only resource consumption impact masuk out of scope.

Upload besar, banyak file, atau penyimpanan penuh tanpa dampak keamanan lain tidak dibayar program ini. Pelajaran batasnya, resource consumption saja lemah. Cari jalur file diproses parser, dimuat layanan, disajikan aktif, atau menimpa file yang dipercaya.

### 9. Shopify, upload arbitrer ke CDN dan XSS di domain CDN Not Applicable

Program Shopify Bug Bounty. Platform HackerOne untuk programnya, kebijakan dibaca dari halaman resmi Shopify. Jenis kasus kebijakan program.
URL https://www.shopify.com/bugbounty/criteria
Status kebijakan CDN arbitrary file upload dan CDN stored XSS ditutup Not Applicable.

Alasan vendornya merchant memang didorong memakai CDN untuk hosting file apa pun, aset merchant berjalan pada konteks terpisah, dan tidak berdampak langsung ke platform. Pelajaran batasnya, domain penyajian menentukan nilai file aktif. Upload HTML atau SVG yang hanya berjalan di domain CDN terpisah tanpa sesi dan tanpa jembatan ke aplikasi utama sering bernilai nol.

### 10. Unico IDtech di HackerOne, upload tanpa dampak atau eksekusi tidak diterima

Program Unico IDtech. Platform HackerOne. Jenis kasus kebijakan program.
URL https://hackerone.com/unico_idtech
Status kebijakan file uploads without impact or execution of malicious code tidak diterima.

Kebijakan yang sama menerima unrestricted file upload bila dampaknya terbukti, contohnya eksekusi, stored XSS, atau path traversal. Pelajaran batasnya, nama kelasnya sama, yang membedakan adalah rantai dampak yang benar benar ditunjukkan.

### 11. Entain di Bugcrowd, upload arbitrer tanpa referensi file terupload di luar scope

Program Entain Public Managed Bug Bounty. Platform Bugcrowd. Jenis kasus kebijakan program.
URL https://bugcrowd.com/engagements/entain-public-mbb-og
Status kebijakan arbitrary file upload without references to an uploaded file masuk out of scope.

Referensi file di sini berarti bukti file hasil upload bisa ditunjuk kembali. Pelajaran batasnya sama dengan Intigriti, simpan URL file, respons penyajian, header, dan bukti siapa yang bisa mengaksesnya sejak percobaan pertama.

## Tidak dihitung

1. Microsoft Guest Check In, traversal konteks sekunder membuka endpoint kunjungan dan PII, MSRC membayar nol menurut writeup peneliti. Alasan resmi nolnya tidak terbaca dan kelas utamanya info disclosure PII, jadi tidak dihitung sebagai pembanding negatif kelas ini. https://blog.faav.net/break-into-any-microsoft-building
2. Kebijakan Intigriti standar yang sama muncul di banyak program, antara lain PDQ, Cloudways, CM.com, Dstny, dan Grafana Labs. Hanya Canada Post yang dihitung supaya satu kalimat kebijakan yang sama tidak digembungkan jadi banyak kasus.
3. Kebijakan Bugcrowd standar soal upload tanpa bukti keberadaan file juga muncul di banyak engagement. EPAM, Ivanti, dan Entain dihitung karena redaksinya beda dan menekankan batas beda, yaitu dampak, resource consumption, dan referensi file.
4. Report individual Intigriti dan YesWeHack berbayar kelas ini tidak ditemukan dengan nominal terbaca. Yang ditemukan dan dihitung adalah vonis informative YesWeHack, duplikat YesWeHack, dan kebijakan Intigriti.
