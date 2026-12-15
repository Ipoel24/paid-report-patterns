# Riset pembanding negatif subdomain takeover

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu subdomain takeover.

Hasil utama 14 kasus negatif dengan alasan triager, vendor, atau kebijakan program yang terbaca. Rinciannya 9 kasus individual, yaitu Sifchain, Acronis, Shopify, Gratipay, Bitwarden, Microsoft Azure DevOps, Codementor, Affirm, dan 8x8, plus 5 kasus kebijakan program, yaitu Intigriti lewat Aikido, Shopify, Agoda, Square lewat Bugcrowd, dan Goldman Sachs. Kasus kebijakan ditandai jelas sebagai kebijakan, bukan report individual, supaya tidak tercampur hitungannya. Pelajaran besarnya satu, dangling DNS saja hampir selalu kalah. Yang dibayar adalah klaim resource terbukti, dan itu pun bisa nol bila hostname tidak pernah dipakai, tidak ada trafik, tidak ada trust lanjutan, atau policy program mengecualikan primitive takeovernya.

## Tema 1. Dangling DNS tanpa takeover terbukti

### 1. Sifchain proxies.sifchain.finance menunjuk Vercel, klaim tidak ditunjukkan

Program Sifchain. Platform HackerOne. URL https://hackerone.com/reports/1487793 Tanggal disclosed 1 Apr 2022. Status akhir Informative.

Alasan diringkas dari isi report dan statusnya: report menunjukkan CNAME ke cname.vercel-dns.com dan menyatakan subdomain bisa diambil untuk halaman login palsu, tetapi tidak menunjukkan hostname berhasil diklaim di Vercel dan konten penyerang tampil dari proxies.sifchain.finance. Dampak yang ditulis adalah potensi phishing dan impersonasi.

Mirip pola PaaS site terhapus dan SaaS custom domain.

Pelajaran batas: fingerprint dan CNAME ke provider yang bisa diklaim belum cukup. Versi berbayarnya mengklaim hostname di akun provider sendiri dan menyajikan file penanda dari subdomain korban, seperti Mozilla Fastly dan Augur GitHub Pages.

### 2. Acronis empat subdomain Marketo, CORS kredensial hanya hipotesis rantai

Program Acronis. Platform HackerOne. URL https://hackerone.com/reports/1018790 Tanggal disclosed 8 Feb 2022. Status akhir Not Applicable.

Alasan diringkas: register, promo, info, dan promosandbox acronis.com menunjuk tujuan Marketo yang terlihat tidak terkonfigurasi, peneliti mengaku tidak punya akun Marketo berbayar dan mengandalkan keterangan support provider bahwa domain tidak dipakai. Ia juga mengklaim CORS kredensial untuk subdomain acronis.com bisa membocorkan data akun. Takeover aktual dan pencurian data tidak didemonstrasikan.

Mirip pola SaaS custom domain dan rantai cookie atau CORS.

Pelajaran batas: rantai dampak besar di atas kertas tidak menyelamatkan primitive yang belum dibuktikan. Klaim dulu hostnamenya, lalu buktikan request kredensial dari origin hasil takeover dengan akun dummy sendiri. Tanpa langkah pertama, triager membaca sisanya sebagai teori.

### 3. Gratipay subdomain takeover yang ternyata bukan isu

Program Gratipay. Platform HackerOne. URL https://hackerone.com/reports/257331 Tanggal disclosed 8 Agu 2017. Status akhir Informative.

Alasan diringkas dari catatan program: report subdomain takeover ini dinilai invalid, program menjadikannya contoh bahwa report yang salah tetap perlu didorong dengan baik, bukan dibayar. Detail hostname dan provider tidak terbaca penuh di sumber yang dibuka.

Mirip pola semua kartu klaim resource.

Pelajaran batas: kemiripan nama, halaman error provider, dan scanner fingerprint bisa false positive. Rantai CNAME harus persis sampai resource yang benar benar bisa didaftarkan ulang, dan klaim harus berhasil sebelum report ditulis sebagai takeover.

### 4. Affirm CNAME ke TLD yang belum terdaftar, takeover hanya teoretis

Program Affirm. Platform HackerOne. URL https://hackerone.com/reports/1312365 Tanggal disclosed 31 Agu 2021. Status akhir Low, nominal konflik antar daftar sehingga tidak diklaim berbayar di riset ini.

Alasan program diringkas: CNAME menunjuk domain dengan TLD yang belum terdaftar, penyerang secara teori bisa mendaftarkan TLD itu, tetapi program menilai jalannya berat, mahal, dan dampaknya tidak besar, lalu menghapus CNAME publik.

Mirip pola delegasi DNS dan zona yatim.

Pelajaran batas: kemungkinan yang butuh mendaftarkan TLD baru bukan klaim resource. Bandingkan Kubernetes NS delegation yang zonanya benar benar bisa dikendalikan dan dibayar 250 dolar AS.

### 5. 8x8 docs.jitsi.net ke Google, verifikasi domain gagal

Program 8x8. Platform HackerOne. URL https://hackerone.com/reports/1354066 Tanggal disclosed tidak terbaca persis di ringkasan yang dibuka. Status akhir resolved Low, bounty kategori Low diberikan satu kali untuk usaha tetapi nominal tidak terbaca, jadi kasus ini bukan negatif murni tanpa bayaran.

Alasan program diringkas: CNAME menunjuk ghs.google.com, peneliti mencoba klaim lewat Google Workspace tetapi verifikasi domain gagal. Tanpa verifikasi ia tidak bisa menerima email atau menerbitkan halaman, dampaknya pada dasarnya tidak ada. Record dihapus. Program menegaskan report berikutnya tanpa risiko dan dampak langsung tidak akan diberi bounty, dan subdomain takeover wajib PoC bekerja, risiko hipotetis tidak valid.

Mirip pola SaaS custom domain dan email.

Pelajaran batas: provider yang menuntut verifikasi kepemilikan mematahkan takeover walau CNAME terlihat dangling. Cek alur klaim provider sampai selesai, termasuk verifikasi TXT, sebelum mengklaim dampak email atau halaman.

## Tema 2. Klaim terbukti tetapi dampak nol atau provider salah baca

### 6. Shopify blog.exchangemarketplace.com, domain diklaim ke store sendiri tetapi tidak eligible bounty

Program Shopify. Platform HackerOne. URL https://hackerone.com/reports/416474 Tanggal report 30 Sep 2018. Status akhir Resolved, severity diturunkan ke Low, tidak eligible bounty.

Alasan program diringkas: blog.exchangemarketplace.com punya record DNS menunjuk Shopify tetapi domain belum diklaim, peneliti menambahkan domain ke store sendiri. Domain belum pernah dipakai dan rencana pemakaiannya ditinggalkan, jadi dampak keamanan takeover ini minimal. Record lama dihapus.

Mirip pola SaaS custom domain dan PaaS site terhapus.

Pelajaran batas: klaim terbukti pun bisa nol bila hostname tidak dipakai, tidak ada trafik, dan tidak ada trust lanjutan. Bandingkan Shipt test.shipt.com yang juga tidak terhubung produksi tetapi dibayar 750 dolar AS. Selisihnya ada pada penilaian program atas riwayat hostname, jadi bukti trafik, tautan resmi, cookie scope, atau pemakaian historis harus ikut dilaporkan.

### 7. Codementor Heroku, nama yang didaftarkan bukan target CNAME korban

Program Codementor. Platform writeup peneliti. URL https://jatindhankhar.in/blog/disclosure-codementor/ Tanggal writeup tidak terbaca persis di ringkasan yang dibuka. Status akhir takeover tidak diakui.

Alasan vendor diringkas: peneliti mengklaim kochi-8109.herokuapp.com, Codementor menyatakan DNS mereka menunjuk herokussl.com, bukan herokuapp.com yang didaftarkan peneliti. Total 50 dolar AS dibayar untuk dua bug lain, bukan takeover.

Mirip pola PaaS app terhapus.

Pelajaran batas: kemiripan nama provider bisa false positive yang memalukan. Baca rantai CNAME persis huruf demi huruf, herokussl dan herokuapp adalah target berbeda, dan buktikan hostname korban menyajikan konten penyerang sebelum menulis judul takeover.

### 8. Bitwarden email.bitwarden.com Mailgun, subdomain tidak dipakai dan intersepsi tidak ditunjukkan

Program Bitwarden. Platform HackerOne. URL https://hackerone.com/reports/272357 Tanggal disclosed 27 Okt 2017. Status akhir Resolved Low, nominal tidak tampil.

Alasan program diringkas: email.bitwarden.com menunjuk Mailgun dan peneliti menyatakan subdomain itu masuk akun Mailgun miliknya dalam proses verifikasi DNS. Bitwarden menyatakan subdomain itu tidak mereka pakai dan CNAME ke mailgun.org dihapus sebagai pencegahan. Intersepsi atau pengiriman email sungguhan tidak didemonstrasikan.

Mirip pola email MX dan SaaS custom domain.

Pelajaran batas: masuk akun provider belum sama dengan membaca email organisasi. Versi berbayarnya Snapchat sc-cdn.net dengan mailbox nyata yang bisa kirim dan terima, dan Uber SendGrid dengan isi email yang benar benar diteruskan ke webhook penyerang.

## Tema 3. Rantai kuat yang ditolak policy

### 9. Microsoft Azure DevOps cloudapp dan wildcard reply_to, token bisa mendarat tetapi nol

Program Microsoft Azure DevOps. Platform MSRC lewat writeup peneliti. URL https://www.binarysecurity.no/posts/2022/11/azure-devops-takeover Tanggal writeup Nov 2022, dilaporkan Feb 2021 menurut ringkasan yang dibuka. Status akhir di luar scope, payout 0 dolar AS.

Alasan vendor diringkas: dua hostname cloudapp Azure bisa diklaim, wildcard visualstudio.com pada reply_to membuat JWT dan FedAuth token bisa dikirim ke endpoint penyerang, tetapi MSRC menyatakan temuan di luar scope karena bergantung pada subdomain takeover.

Mirip pola OAuth redirect dan rantai trust lanjutan.

Pelajaran batas: ini contoh OAuth redirect terkuat di riset ini dan hasilnya nol. Rantai teknis yang sempurna tetap kalah oleh policy yang mengecualikan primitive takeover. Baca policy soal subdomain takeover sebelum membangun rantai OAuth, dan jangan menganggap whitelist redirect otomatis berarti dibayar.

## Tema 4. Kebijakan program yang menyatakan batasnya eksplisit

### 10. Kebijakan Intigriti lewat Aikido, tanpa mengambil alih subdomain berarti di luar scope

Program Aikido Security. Platform Intigriti, kasus kebijakan bukan report individual. URL https://app.intigriti.com/programs/aikido/aikido/detail Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah di luar scope.

Alasan vendor diringkas: subdomain takeover tanpa mengambil alih subdomain masuk daftar di luar scope, bersama semua hal terkait email spoofing, SPF, DMARC, dan DKIM. Pola kalimat yang sama berulang di banyak program Intigriti.

Mirip pola semua kartu, terutama dangling DNS dan email SPF.

Pelajaran batas: di Intigriti, laporan dangling saja dan laporan SPF saja sama sama gugur di pintu policy. Yang harus dibawa adalah subdomain yang sudah benar benar diambil alih, dan untuk email harus ada dampak di luar spoofing.

### 11. Kebijakan Shopify, takeover teoretis Not Applicable dan kebanyakan dangling CVSS nol

Program Shopify. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/shopify/policy_versions?type=team&change=3740142 Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk takeover teoretis tanpa bukti pendukung.

Alasan vendor diringkas: report dangling domain dinilai kasus per kasus dari kemungkinan record benar benar diambil, kemungkinan trafik ke hostname, dan tujuan domain. Kebanyakan report seperti ini CVSS 0 dan tidak eligible bounty.

Mirip pola klaim resource terbukti dan kasus blog.exchangemarketplace.com.

Pelajaran batas: tiga pertanyaan Shopify adalah checklist sebelum submit di program mana pun. Bisakah record benar benar diambil, adakah trafik ke hostname, dan untuk apa domain itu dulu dipakai. Jawaban lemah di ketiganya berarti slot jangan dipakai.

### 12. Kebijakan Agoda, SPF Not Applicable dan hosted zone di luar domain inti ditolak

Program Agoda Public. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/agoda-public Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable.

Alasan vendor diringkas: subdomain takeover by dangling DNS dinilai None sampai Medium, tetapi SPF records related issue masuk Not Applicable, dan hosted zone takeover di luar agoda.com dan rocketmiles.com juga Not Applicable.

Mirip pola email SPF dan delegasi DNS.

Pelajaran batas: SPF yang longgar, include yang yatim, atau DMARC yang lemah tidak otomatis jadi email takeover. Yang dibayar adalah mailbox atau webhook yang menerima email sungguhan, atau pesan terkirim yang lolos alignment, dan zonanya harus berada di domain inti program.

### 13. Kebijakan Square lewat Bugcrowd, MX Mailgun Not Applicable kecuali bisa kirim pesan sungguhan

Program Square. Platform Bugcrowd, kasus kebijakan bukan report individual. URL https://bugcrowd.com/engagements/square Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk MX takeover Mailgun yang belum terbukti mengirim.

Alasan vendor diringkas: high impact subdomain takeover dinilai P2 dan basic subdomain takeover P3, tetapi MX takeover lewat Mailgun Not Applicable kecuali domain terverifikasi di Mailgun dan penyerang bisa mengirim pesan sungguhan, dengan header lengkap sebagai bukti.

Mirip pola email MX dan kartu rantai trust lanjutan.

Pelajaran batas: rubric ini adalah standar bukti email yang paling jelas. Sertakan pesan terkirim, header lengkap, dan status verifikasi domain di provider. Klaim hostname di akun Mailgun saja, seperti Bitwarden, tidak memenuhi standar ini.

### 14. Kebijakan Goldman Sachs, tanpa PoC HTML yang bekerja ditutup Not Applicable

Program Goldman Sachs. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/goldmansachs Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable tanpa PoC bekerja.

Alasan vendor diringkas: peneliti wajib membuktikan domain sudah diambil alih dan masih dalam penguasaannya, PoC HTML berisi username HackerOne wajib dan sebaiknya di subdirectory. Reward standar 750 dolar AS, domain inti tertentu bisa sampai 1.500 dolar AS, dinilai dari cookie scoping, signifikansi historis, dan volume trafik.

Mirip pola semua kartu klaim resource dan cookie scope.

Pelajaran batas: standar buktinya bisa dipakai di program mana pun. File penanda berisi username di subdirectory, hostname masih dalam penguasaan saat triage, lalu tambahkan bukti cookie scope, signifikansi historis, dan trafik untuk menaikkan harga dari tarif dasar.

## Tidak dihitung

Sifchain SPF report 1188725 Informative tidak dihitung terpisah karena temanya SPF tanpa takeover dan sudah terwakili kebijakan Agoda serta Intigriti. Gratipay Piwik report 111078 resolved tidak eligible karena report masuk sebelum program berbayar dimulai, itu soal tanggal program, bukan batas mekanisme, jadi tidak dihitung. Legal Robot mail.legalrobot.com report 250766 Informative dan Paragon report 180393 Not Applicable tidak dihitung karena alasan triagernya tidak terbaca di sumber yang dibuka. Kebijakan Unity yang mengecualikan subdomain takeover, Swiss Post yang menuntut file TXT berisi MD5 username dan menolak dangling hipotetis, OTTO yang menolak takeover tanpa PoC exploitable penuh, Dyson yang memotong bounty 50 persen tanpa takeover aktual, HubSpot yang menuntut file HTML penanda, dan Uber yang menaruh dangling IP di luar scope semuanya sejalan dengan 14 kasus di atas, tidak dihitung terpisah supaya file ini tetap di batas 10 sampai 15 kasus.
