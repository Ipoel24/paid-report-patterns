# Riset CSRF Clickjacking Open Redirect Negatif 15 Des 2026

File pembanding untuk riset berbayar CSRF clickjacking open redirect tanggal yang sama. Isinya 13 kasus negatif, terdiri 7 report atau kasus individual dan 6 kebijakan program. Fungsinya menunjukkan batas penolakan, bukan daftar temuan yang gagal total. Sebagian kasus diperbaiki tetapi tidak dibayar, sebagian duplicate atau informative, sebagian ditolak sejak kebijakan.

Tema besarnya empat. Frameable tanpa aksi bernilai atau interaksi tidak realistis ditolak. Login dan logout CSRF tanpa rantai ditolak atau dihargai kecil. Open redirect polos tanpa token dan tanpa aksi lanjutan ditolak di program modern. Judul besar tidak menyelamatkan report duplicate dan informative.

## Kasus individual

### 1. Microsoft admin clickjacking diperbaiki tanpa bounty

Program Microsoft. Status diperbaiki, bounty 0 dolar AS menurut peneliti.
URL asli https://freedium-mirror.cfd/https://cybersecuritywriteups.com/story-of-clickjacking-in-microsoft-leads-to-privilege-escalation-account-takeover-of-admin-a04453ed47fc

Peneliti mendemonstrasikan privilege escalation ke global admin dan account takeover admin lewat portal Microsoft yang bisa diframe. Microsoft memperbaiki portal, tetapi menyatakan temuan tidak memenuhi bar immediate servicing, severity moderate menurut peneliti, dan tidak memberi bounty.

Mirip pola clickjacking aksi bernilai nomor 20 dan 23 di file berbayar.
Pelajaran batas: aksi admin saja tidak menjamin bayar. Realisme interaksi, posisi korban, dan bar servicing program bisa memotong bounty sampai nol walau perbaikan dilakukan.

### 2. Google Cloud Print clickjacking dua klik ditolak

Program Google VRP. Status ditolak sebagai temuan VRP menurut peneliti.
URL asli https://blog.securelayer7.net/clickjacking-vulnerability-google-cloud-print/

Halaman Google Cloud Print kehilangan perlindungan frame, tetapi eksploitasi butuh dua klik korban. Peneliti menyebut Google tidak menganggapnya memenuhi syarat VRP karena aturan dua klik.

Mirip pola clickjacking aksi bernilai, tetapi gagal di jumlah interaksi.
Pelajaran batas: clickjacking yang dibayar di inti berbayar adalah satu klik aksi bernilai. Klik kedua untuk konfirmasi memberi korban kesempatan sadar dan sering membunuh nilai report.

### 3. Lichess OAuth open redirect duplicate

Program Lichess di HackerOne report 3099816. Status Duplicate, Low, disclosed 15 May 2025 menurut daftar disclosed CyberSIXT. Bounty 0 dolar AS.
URL asli https://hackerone.com/reports/3099816

Judul report menyebut open redirect di alur OAuth dengan potensi phishing. Status akhirnya duplicate. Konteks OAuth tidak mengubah hasil karena temuan yang sama sudah masuk lebih dulu.

Mirip pola open redirect berantai token dan pola trust origin polos.
Pelajaran batas: di alur OAuth, novelty dan bukti code atau token bocor sama pentingnya. Judul OAuth plus phishing tanpa bukti baru tetap duplicate.

### 4. Yelp clickjacking informative

Program Yelp di HackerOne report 197115. Status Informative, Low, disclosed 9 Nov 2017 menurut daftar disclosed CyberSIXT. Bounty 0 dolar AS.
URL asli https://hackerone.com/reports/197115

Clickjacking pada domain utama Yelp berakhir informative. Report sejenis di program yang sama untuk edit nama bisnis dan bookmark restoran juga informative. Aksi yang bisa ditipu dinilai tidak cukup sensitif.

Mirip pola clickjacking aksi bernilai, tetapi aksinya ringan.
Pelajaran batas: bookmark dan edit ringan tidak setara hapus developer app atau angkat owner. Tanpa aksi destruktif atau kepemilikan, frameable berakhir informative.

### 5. Nextcloud clickjacking duplicate

Program Nextcloud di HackerOne report 661768. Status Duplicate, severity None, disclosed 11 Nov 2019 menurut daftar disclosed CyberSIXT. Bounty 0 dolar AS.
URL asli https://hackerone.com/reports/661768

Clickjacking Nextcloud ditutup duplicate dengan severity None. Program yang sama membayar login CSRF OIDC 500 dolar AS di file berbayar, jadi penolakan ini spesifik ke temuan frame dan duplikasinya, bukan ke semua client trust.

Mirip pola clickjacking aksi bernilai.
Pelajaran batas: cek disclosed program yang sama sebelum submit clickjacking. Kelas ini padat duplikat karena permukaan frame mudah ditemukan scanner.

### 6. Stripo clickjacking kredensial MailChimp informative

Program Stripo di HackerOne report 737625. Status Informative, Medium, disclosed 8 Jan 2020 menurut daftar disclosed CyberSIXT. Bounty 0 dolar AS.
URL asli https://hackerone.com/reports/737625

Judul report menyentuh clickjacking dan kredensial MailChimp, severity Medium, tetapi hasil akhirnya informative. Judul yang terdengar berat tidak cukup tanpa rantai bukti yang diterima triager.

Mirip pola clickjacking aksi bernilai dan kebocoran kredensial.
Pelajaran batas: klaim kredensial lewat frame wajib dibuktikan sampai kredensial benar benar berpindah. Tanpa itu severity di judul tidak menolong.

### 7. Kubernetes clickjacking informative

Program Kubernetes di HackerOne report 832593. Status Informative, severity None, disclosed 23 Jul 2020 menurut daftar disclosed CyberSIXT. Bounty 0 dolar AS.
URL asli https://hackerone.com/reports/832593

Clickjacking pada permukaan Kubernetes berakhir informative severity None. Bandingkan Argo CD CSRF 4.660 dolar AS di file berbayar yang dibayar karena API admin cluster benar benar bisa dipanggil sebagai korban.

Mirip pola clickjacking aksi bernilai di permukaan infrastruktur.
Pelajaran batas: nama permukaan besar tidak mengangkat frameable. Yang dibayar adalah aksi admin yang terbukti jalan, bukan kedekatan dengan cluster.

## Kebijakan program

### 8. Intigriti menolak clickjacking tanpa proven impact

Kebijakan program Intigriti di platform Intigriti. Status out of scope bersyarat.
URL asli https://app.intigriti.com/programs/intigriti/intigriti/detail

Kebijakan menolak clickjacking without proven impact dan interaksi user yang tidak realistis. Dua syarat itu persis membedakan inti berbayar nomor 20, 22, 23, 25, 27 dari kasus negatif nomor 2, 4, 7.

Mirip pola clickjacking aksi bernilai.
Pelajaran batas: baca kebijakan sebelum membuat PoC frame. Bila program mensyaratkan proven impact, PoC wajib menunjukkan state berubah, bukan halaman terframe.

### 9. Anthropic clickjacking tanpa sensitive action out of scope

Kebijakan program Anthropic di HackerOne. Status out of scope bersyarat.
URL asli https://hackerone.com/anthropic

Clickjacking tanpa sensitive action dinyatakan out of scope. Rumusan ini adalah versi kebijakan dari pelajaran Yelp dan Kubernetes.

Mirip pola clickjacking aksi bernilai.
Pelajaran batas: sensitive action harus disebut eksplisit di report. Bila aksi terbaik hanya like, bookmark, atau navigasi, jangan submit sebagai clickjacking berbayar.

### 10. Bumble clickjacking statis dan login CSRF email dikecualikan

Kebijakan program Bumble di HackerOne. Status out of scope bersyarat.
URL asli https://hackerone.com/bumble

Clickjacking pada halaman statis tanpa meaningful interaction dikecualikan. One click authorisation dari email dan login CSRF lewat link tersebut juga dikecualikan. Program secara eksplisit menutup dua jalur yang di program lain pernah dibayar kecil.

Mirip pola clickjacking aksi bernilai dan pola login CSRF.
Pelajaran batas: login CSRF lewat link email adalah jalur yang sudah dikenal program dan sering dikecualikan di muka. Cek pengecualian sebelum menghabiskan waktu di rantai session.

### 11. Acronis unauthenticated login dan logout CSRF out of scope

Kebijakan program Acronis di HackerOne. Status out of scope.
URL asli https://hackerone.com/acronis

Login CSRF dan logout CSRF tanpa autentikasi dinyatakan out of scope. Ini sejalan dengan harga login CSRF murni 300 sampai 500 dolar AS di file berbayar, sebagian program memilih nol.

Mirip pola login CSRF murni.
Pelajaran batas: logout CSRF hampir tidak pernah bernilai sendiri. Login CSRF hanya layak bila dirantai ke linking, token, atau data yang masuk akun penyerang dan kebijakan tidak mengecualikannya.

### 12. Snapchat open redirect dampak rendah non qualifying

Kebijakan program Snapchat di HackerOne. Status non qualifying bersyarat.
URL asli https://hackerone.com/snapchat

Open redirect berdampak rendah dinyatakan non qualifying kecuali dirantai untuk mencuri OAuth token, SSRF, atau dampak lain. Program yang sama membayar rantai login CSRF dan token SSO 7.500 dolar AS, jadi batasnya bukan anti redirect, melainkan anti redirect tanpa hasil.

Mirip pola open redirect trust origin polos, dan syarat rantainya menunjuk pola token.
Pelajaran batas: di program modern redirect polos harus naik kelas lewat token atau aksi lanjutan sebelum layak submit.

### 13. Grab open redirect out of scope kecuali dampak tambahan

Kebijakan program Grab di HackerOne. Status out of scope bersyarat.
URL asli https://hackerone.com/grab

Open redirect out of scope kecuali mencuri sensitive information, memicu unauthorized action, atau dirantai membypass restriction. Rumusan ini sama arahnya dengan Snapchat, Flipkart, dan CS Money yang juga mensyaratkan dampak tambahan, tidak dihitung terpisah di sini agar tidak mengulang bunyi yang sama.

Mirip pola open redirect trust origin polos.
Pelajaran batas: pola redirect polos 50 sampai 1.200 dolar AS di file berbayar adalah pola historis dan program tertentu. Di program dengan kebijakan seperti Grab, pola yang hidup hanya redirect berantai token atau aksi.

## Ringkasan batas

Clickjacking dibayar bila satu klik menjalankan aksi bernilai dan frame protection benar benar bypass. Ditolak bila dua klik, aksi ringan, halaman statis, duplicate, atau hanya frameable.

Login CSRF dibayar kecil bila murni, naik bila account linking atau rantai token terbukti. Ditolak bila kebijakan mengecualikan login dan logout CSRF atau link email.

Open redirect dibayar besar bila code atau token sampai ke penyerang. Dibayar kecil di sebagian program bila hanya trust phishing. Ditolak di program modern bila tidak ada token, sensitive information, unauthorized action, atau bypass restriction.
