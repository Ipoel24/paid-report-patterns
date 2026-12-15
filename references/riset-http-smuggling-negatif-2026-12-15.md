# Riset penolakan HTTP request smuggling dan desync, 15 Des 2026

Tanggal riset 15 Des 2026. Hasil utama 13 kasus negatif terbaca dari sumber publik, terdiri dari 8 report individual informative atau not applicable, 3 kasus scope dan known issue dari paper riset, dan 2 contoh kebijakan program. Pola penolakannya konsisten, desync tanpa dampak lintas user terbukti, label kelas yang salah, permukaan di luar scope, dan known issue kompatibilitas berhenti tanpa bayaran walau tekniknya nyata.

## Tema dampak belum terbukti

### 1. Brave publishers, klaim CL.TE dengan dampak generik

Program Brave, platform HackerOne, report 866382. Disclosed 4 Jun 2020. Status akhir informative, severity High.
URL asli https://hackerone.com/reports/866382

Isi report yang terbaca adalah klaim CL.TE request smuggling di publishers.basicattentiontoken.org dengan daftar dampak generik session hijacking, privilege escalation, dan cache poisoning, plus pengakuan dampak persisnya tidak bisa diprediksi karena pengujian unauthenticated. Tidak ada token korban, cache beracun, atau respons user lain yang ditunjukkan.

Mirip pola response queue poisoning dan panen sesi, tetapi berhenti di klaim.
Pelajaran batas, daftar dampak generik dari template tidak menggantikan bukti lintas user, desync oracle saja bisa berhenti informative.

### 2. JamieWeb, host header injection dilabeli request smuggling

Program JamieWeb, platform HackerOne, report 643225. Disclosed 9 Mar 2020. Status akhir informative, severity Medium.
URL asli https://hackerone.com/reports/643225

Isi yang terbaca sebenarnya Host header bisa diganti ke luar domain dan server menjawab 421 Misdirected Request. Dampak password reset poisoning, cache poisoning, internal host, dan XSS hanya disebut sebagai kemungkinan. Tidak ada batas request yang bergeser dan tidak ada request kedua.

Mirip pola header injection naik jadi desync, tetapi tidak pernah naik.
Pelajaran batas, Host header berubah dan 421 bukan desync, label kelas yang salah plus rantai dampak belum terbukti melemahkan report sejak awal.

### 3. curl, analisis TE plus CL tanpa pasangan parser konkret

Program curl, platform HackerOne, report 3249936. Status akhir not applicable, severity Medium.
URL asli https://hackerone.com/reports/3249936

Klaimnya curl tidak menolak request yang membawa Transfer-Encoding dan Content-Length sekaligus, sehingga bisa jadi smuggling bila melewati intermediary yang menafsirkan berbeda. Pasangan parser konkret dan korban nyatanya tidak ditunjukkan.

Mirip pola parser server inti, tetapi di sisi client.
Pelajaran batas, analisis kode dan skenario intermediary hipotetis belum cukup untuk vendor client, perlu pasangan parser konkret dan dampak nyata.

### 4. curl, response desync di proxy CONNECT

Program curl, platform HackerOne, report 3623064. Status akhir informative, severity Low.
URL asli https://hackerone.com/reports/3623064

Judulnya HTTP/1.1 response desynchronization lewat header CL dan TE yang konflik di proxy CONNECT. Jalurnya khusus proxy CONNECT dan severity akhirnya rendah.

Mirip pola zero length desync, tetapi di jalur proxy yang sempit.
Pelajaran batas, desync response di jalur khusus bisa informative bila korban dan penggunaan ulang koneksinya tidak konkret.

### 5. curl, framing violation saat transfer decoding dimatikan

Program curl, platform HackerOne, report 4025056. Status akhir informative, severity Medium.
URL asli https://hackerone.com/reports/4025056

Judulnya HTTP/1.1 response framing violation dan unsafe connection reuse saat transfer decoding dimatikan. Prasyaratnya konfigurasi transfer decoding yang dimatikan pengguna sendiri.

Mirip pola parser longgar, tetapi butuh konfigurasi nondefault.
Pelajaran batas, prasyarat konfigurasi yang dimatikan sendiri menurunkan nilai report parser sampai informative.

### 6. curl, klaim HTTP/3 QPACK CRLF severity Critical

Program curl, platform HackerOne, report 3479203. Status akhir informative, severity Critical menurut dataset.
URL asli https://hackerone.com/reports/3479203

Judulnya HTTP/3 protocol smuggling dan header injection lewat CRLF di konversi nilai QPACK. Severity klaimnya tertinggi di daftar ini, status akhirnya tetap informative.

Mirip pola header injection naik jadi desync, tetapi jalurnya belum diterima vendor.
Pelajaran batas, severity klaim tinggi tidak menyelamatkan report bila vendor menilai jalur eksploitasinya belum terbukti.

### 7. curl, Transfer-Encoding chunked sesudah redirect

Program curl, platform HackerOne, report 3793495. Status akhir not applicable, severity Low.
URL asli https://hackerone.com/reports/3793495

Judulnya incomplete suppression of Transfer-Encoding chunked header in HTTP/2 after redirect from HTTP/1.1. Header framing yang tersisa sesudah redirect dinilai bukan kerentanan yang berlaku.

Mirip pola downgrade protokol, tetapi header sisa saja.
Pelajaran batas, header framing yang tersisa tanpa batas pesan yang benar benar bergeser bisa ditutup not applicable.

### 8. curl, CRLF request line lewat opsi client sendiri

Program curl, platform HackerOne, report 4121689. Status akhir not applicable, severity High menurut dataset.
URL asli https://hackerone.com/reports/4121689

Judulnya CRLF injection in the HTTP request-line via CURLOPT_REQUEST_TARGET. Injeksinya butuh penyerang mengontrol opsi clientnya sendiri.

Mirip pola request line injection, tetapi penyerangnya mengontrol client sendiri.
Pelajaran batas, injeksi yang butuh kontrol opsi client sendiri lemah sebagai batas keamanan vendor, self injection tidak dibayar.

## Tema scope dan known issue

### 9. Netlify, CL.0 response queue poisoning di luar scope

Kasus paper PortSwigger 2025, bukan report publik. Program Netlify di HackerOne.
URL asli https://portswigger.net/research/http1-must-die

Dampaknya besar, stream respons dari situs situs di CDN Netlify bisa dibaca lewat CL.0 response queue poisoning. Netlify menjawab situs yang memakai Netlify berada di luar scope dan tidak memberi bounty. Serangannya juga berhenti bekerja tidak lama sesudah ditemukan menurut paper.

Mirip pola response queue poisoning, dampaknya bahkan lebih besar dari yang dibayar.
Pelajaran batas, dampak platform tidak otomatis masuk scope, batas pemilik permukaan harus dibaca sebelum bukti berbahaya dikumpulkan.

### 10. Netlify, Expect membocorkan header respons dianggap by design

Kasus paper PortSwigger 2025 yang sama.
URL asli https://portswigger.net/research/http1-must-die

Expect membuat blok header kedua sehingga frontend gagal membuang header respons sensitif dan banner server terekspos. Netlify menyebutnya by design menurut paper.

Mirip pola Expect dan zero length, tetapi berhenti di banner dan header internal.
Pelajaran batas, header internal bocor dan banner saja bisa dinilai desain, perlu rantai ke data atau aksi sensitif.

### 11. AWS ALB dan IIS, header discrepancy tidak dipatch demi kompatibilitas

Kasus paper PortSwigger 2025.
URL asli https://portswigger.net/research/http1-must-die

ALB tidak melihat Host yang terobfuscasi sementara IIS melihatnya. CL.TE diblokir Desync Guardian, H2.TE sempat bypass, header smuggling masih bisa IP spoofing dan kadang auth bypass. AWS sudah mengetahui dan memilih tidak mempatch demi kompatibilitas client HTTP/1 lama, mitigasinya ada di setting pelanggan.

Mirip pola downgrade protokol dan obfuscation header.
Pelajaran batas, known issue dan kompatibilitas bisa membunuh bounty di vendor platform, target pelanggan dengan setting salah adalah program berbeda yang harus dibuktikan sendiri.

### 12. Cloudflare, dibayar 1.500 dolar AS tetapi direklasifikasi bukan smuggling

Program Cloudflare, platform HackerOne, report 3622877. Disclosed 14 Sep 2026. Status akhir resolved, payout 1.500 dolar AS.
URL asli https://hackerone.com/reports/3622877

Judul awalnya request smuggling, program menyatakan judul yang tepat adalah request inspection bypass lewat h2c upgrade tunneling yang tidak disengaja, dan tegas menyebut tidak ada request smuggling atau desync. Pingora meneruskan h2c upgrade sehingga request berikutnya melewati filter per request.

Mirip pola downgrade protokol di permukaan, mekanismenya tunneling.
Pelajaran batas, label smuggling di judul tidak menentukan kelas, dampak inspection bypass tetap dibayar tetapi tidak boleh dipakai sebagai bukti pola desync.

## Tema kebijakan tanpa dampak terbukti

### 13. Kebijakan Monzo dan template Intigriti, smuggling tanpa proven impact

Kasus kebijakan program, bukan report individual. Platform Intigriti.
URL asli https://bugbounty.fyi/programs/monzo-public-bug-bounty-program

Kebijakan Monzo menyebut HTTP request smuggling atau tunnelling tanpa proven impact sebagai no bounty bugs, sejajar self XSS tanpa kompromi user lain. Kalimat yang sama, HTTP Request smuggling without any proven impact, muncul sebagai out of scope di program Intigriti sendiri dan banyak program Intigriti lain seperti VRT, Posti, SimScale, BMC, Exact, Libelle, CM.com, BorgWarner, dan Flywire. Template yang sama juga terbaca di kebijakan Entain lewat Bugcrowd. Semua template itu dihitung satu kasus kebijakan di file ini supaya tidak mengulang kalimat yang sama.

Mirip semua pola kartu, pintunya ditutup di kebijakan sebelum teknik dinilai.
Pelajaran batas, di program model ini timing probe dan desync oracle sendiri belum cukup, bukti dampak lintas user adalah syarat masuk, bukan bonus.

## Batas yang terbaca dari 13 kasus

Yang dibayar di file berbayar selalu punya satu dari tiga penutup bukti, konten penyerang diterima user bersih berikutnya, data atau sesi user lain sampai ke penyerang, atau parser inti terbukti memecah satu request jadi dua di stack realistis. Yang berhenti di daftar ini tidak punya penutup itu, atau penutupnya ada tetapi permukaannya di luar scope, known issue, atau label kelasnya salah. Vendor client seperti curl adalah etalase paling keras untuk kelas ini, 6 dari 13 kasus negatif berasal dari curl dan semuanya berhenti informative atau not applicable walau severity klaimnya sampai Critical.
