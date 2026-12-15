# Riset pembanding negatif XSS dan client side

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di xss-client-side.md.

Hasil utama 12 kasus negatif dengan alasan triager atau kebijakan program yang terbaca dari sumber yang dibuka atau hasil pencarian rinci yang menampilkan teks kebijakannya. Rinciannya 3 kasus individual atau konteks report, yaitu Swisscom, Quora, dan known issue Shopify yang terbaca di report berbayar Shopify, plus 9 kasus kebijakan program yang menyatakan batas penolakannya secara eksplisit, dari YesWeHack, ZECIBLE lewat YesWeHack, Ripio, Mattermost, Shopify, Netflix, Informatica, Trello lewat Bugcrowd, dan Intigriti. Kasus kebijakan ditandai jelas sebagai kebijakan, bukan report individual, supaya tidak tercampur hitungannya. Report negatif individual Intigriti dan YesWeHack tidak menghasilkan alasan triager yang terbaca, yang terbaca aturan programnya.

## Tema 1. Script jalan di akun sendiri belum menembus batas

### 1. Swisscom SVG profile image, script jalan saat file mentah dibuka sendiri

Program Swisscom. Platform program direct Swisscom. URL https://bugbounty.wiki/r/writeups-when-alert-document-cookie-on-a-first-party-subdomain-still-gets-marke Tanggal writeup 10 Des 2026. Status akhir Not Applicable.

Alasan triager diringkas: sudah diketahui, script hanya jalan saat membuka raw image di tab baru pada akun peneliti sendiri, dampak ke user lain tidak terbukti, tim memilih tidak bertindak di bawah aturan validitasnya.

Mirip pola stored XSS file SVG dan nama profil.

Pelajaran batas: file aktif di subdomain first party belum cukup. Versi berbayar butuh korban lain yang membuka dalam konteks aplikasi, cookie atau aksi korban terbukti, atau render otomatis ke user lain. Bandingkan Bing metadata dan Shopify staff name yang callbacknya dari permukaan user atau internal lain.

### 2. Quora self XSS javascript URL, perilaku browser bukan bug Quora

Program Quora. Platform HackerOne. URL https://hackerone.com/reports/228539 Tanggal disclosed 22 Mei 2017. Status akhir Not Applicable.

Alasan triager diringkas: menjalankan javascript URL di address bar adalah perilaku browser untuk window saat ini, bukan XSS Quora, tidak ada mitigasi yang bisa dipasang Quora untuk itu.

Mirip pola reflected dan DOM sink yang butuh korban menempel payload sendiri.

Pelajaran batas: payload yang korban ketik atau tempel sendiri ke address bar atau console bukan delivery. Versi berbayar butuh link, pesan, file, atau data tersimpan yang mengantar payload ke korban tanpa korban menjalankan kode sendiri.

### 3. Shopify storefront dan preview known issue, yang dibayar hanya admin

Program Shopify. Platform HackerOne, konteks report individual berbayar. URL https://hackerone.com/reports/978125 Tanggal disclosed 15 Sep 2020. Status akhir reportnya resolved berbayar 1.000 dolar AS untuk eksekusi admin products, bagian storefront dan shopifypreview.com dinyatakan known issue.

Alasan program diringkas: merchant memang boleh HTML di deskripsi toko dan produk, script di storefront dan preview adalah perilaku yang diketahui, yang valid hanya eksekusi di admin products.

Mirip pola rich text editor dan sanitizer bypass.

Pelajaran batas: konteks eksekusi menentukan harga. Storefront toko sendiri, preview, iframe theme editor, dan checkout toko sendiri bisa nol. Admin platform, admin toko lain, staff, dan internal tool adalah batas yang dibayar.

## Tema 2. Alert saja tidak cukup, wajib dampak ke user lain

### 4. Kebijakan ZECIBLE lewat YesWeHack, alert dan document.domain informative

Program ZECIBLE. Platform YesWeHack, kasus kebijakan bukan report individual. URL https://yeswehack.com/programs/zecible-public-bug-bounty-program Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah informative tanpa reward untuk script execution saja.

Alasan vendor diringkas: XSS eligible hanya bila dampak nyata ke user lain terbukti, membaca data yang khusus untuk user itu atau melakukan aksi atas namanya, PoC alert, document.domain, penanda visual, atau isi halaman sendiri tidak cukup.

Mirip pola semua kartu XSS.

Pelajaran batas: di program model ini alert adalah awal, bukan bukti akhir. Siapkan aksi atau data korban dummy yang terbaca dari origin korban.

### 5. Kebijakan Ripio, reflected alert Not Applicable kecuali account takeover atau aksi sensitif

Program Ripio. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/ripio Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk reflected XSS alert saja.

Alasan vendor diringkas: reflected XSS yang hanya alert atau manipulasi DOM tidak sensitif ditolak, valid hanya bila account takeover atau sensitive action execution terbukti lewat link yang bisa diklik atau iframe, self XSS paste console di luar scope kecuali dirantai.

Mirip pola reflected parameter dan DOM sink.

Pelajaran batas: reflected di origin sensitif pun bisa nol di program yang menuntut rantai dampak. Baca kebijakan sebelum menghabiskan slot, dan buktikan aksi sensitif dengan akun dummy sendiri bila program menuntutnya.

### 6. Kebijakan Netflix, self XSS console paste dan klaim tanpa payload working ditolak

Program Netflix. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/netflix Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk excluded submission types.

Alasan vendor diringkas: self XSS, console paste DOM XSS, dan klaim XSS tanpa payload yang bekerja masuk excluded, report scanner atau teori tanpa bukti juga Not Applicable.

Mirip pola DOM clobbering dan prototype pollution yang baru mekanisme.

Pelajaran batas: mekanisme client side tanpa payload jalan di origin korban tidak naik. Prototype pollution dan DOM clobbering wajib ditutup gadget yang benar benar eksekusi.

### 7. Kebijakan Informatica, self XSS yang tidak bisa eksploitasi user lain Not Applicable

Program Informatica. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/informatica Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable.

Alasan vendor diringkas: self XSS yang tidak bisa dipakai mengeksploitasi user lain masuk non qualifying, begitu juga best practice concern dan browser usang.

Mirip pola stored nama dan profil.

Pelajaran batas: pertanyaan pertama triager adalah siapa korban selain penyerang. Bila jawabannya tidak ada, berhenti atau cari delivery ke user lain.

## Tema 3. Delivery, konteks, dan mitigasi menentukan vonis

### 8. Kebijakan YesWeHack, self XSS dan host header XSS non qualifying

Program YesWeHack. Platform YesWeHack, kasus kebijakan bukan report individual. URL https://yeswehack.com/programs/yes-we-hack Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah non qualifying.

Alasan vendor diringkas: self XSS dan XSS yang tidak bisa dieksploitasi seperti lewat HTTP Host header tidak qualifying, walau XSS termasuk qualifying vulnerability.

Mirip pola reflected header dan error page.

Pelajaran batas: Host header reflection sendirian lemah. Versi berbayar seperti Azure Front Door menang karena desync mengantar payload ke user lain, bukan karena Host dipantulkan ke penyerang sendiri.

### 9. Kebijakan Mattermost, self XSS tanpa skenario masuk akal Not Applicable

Program Mattermost. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/mattermost Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk self XSS tanpa reasonable attack scenario.

Alasan vendor diringkas: umumnya diterima bila maksimum dua langkah, contoh tempel payload ke input lalu klik preview, reflected XSS dampak minimal bisa low bukan medium.

Mirip pola markdown renderer dan preview.

Pelajaran batas: hitung langkah korban. Dua langkah yang wajar masih bisa hidup, paste console, inspect element, dan langkah teknis berlapis membunuh klaim.

### 10. Kebijakan Shopify, HTML merchant dan header control di luar scope

Program Shopify. Platform HackerOne, kasus kebijakan bukan report individual. URL https://www.shopify.com/bugbounty/criteria Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk known issue XSS.

Alasan vendor diringkas: merchant boleh HTML di deskripsi toko dan produk, storefront, iframe theme editor, legacy rich text Blogs dan Pages, checkout toko sendiri, XSS yang butuh kontrol penuh header seperti Referer dan Host, inspect element, dan self XSS tanpa skenario masuk akal di luar scope.

Mirip pola rich text, storefront, dan header reflection.

Pelajaran batas: peta konteks boleh HTML wajib dibuat sebelum hunt editor. Yang dicari adalah bocor ke admin, staff lain, internal tool, atau toko lain.

### 11. Kebijakan Trello lewat Bugcrowd, self XSS, User Agent, dan CSP blocked ditolak

Program Trello. Platform Bugcrowd, kasus kebijakan bukan report individual. URL https://bugcrowd.com/engagements/trello Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diterima.

Alasan vendor diringkas: self XSS tidak diterima, XSS yang butuh akses lokal seperti User Agent header tidak diterima, XSS yang scriptnya diblokir CSP produk tidak diterima kecuali bypass didokumentasikan, powerup pihak ketiga hanya dipertimbangkan bila bisa mencuri token Trello korban.

Mirip pola HTML injection, header sink, dan plugin pihak ketiga.

Pelajaran batas: HTML injection yang tertahan CSP adalah setengah jalan. Report Teams menang karena bypass CSP Angular didokumentasikan, report Trello menang karena token korban benar benar dicuri.

### 12. Kebijakan Intigriti, self XSS dan content injection tanpa ubah HTML di luar scope

Program Intigriti. Platform Intigriti, kasus kebijakan bukan report individual. URL https://app.intigriti.com/programs/intigriti/intigriti/detail Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: self XSS yang tidak bisa mengeksploitasi user lain, content injection tanpa bisa mengubah HTML, dan same site scripting masuk daftar out of scope programnya sendiri.

Mirip pola HTML injection dan DOM sink.

Pelajaran batas: mengubah teks halaman sendiri belum XSS. Wajib ada perubahan HTML yang berujung script di browser user lain atau aksi atas nama korban.

## Tidak dihitung

Starbucks Teavana wishlist reflected XSS awalnya Duplicate lalu dibuka lagi dan akhirnya resolved berbayar, jadi bukan negatif final. Imgur stored XSS profile awalnya ditandai duplicate lalu accepted dan resolved, bukan negatif final. PortSwigger self XSS console dan kebijakan DANA serta Telenor Sweden lewat YesWeHack terbaca dari pencarian awal sesi, tetapi tidak dimasukkan hitungan utama supaya tema self XSS dan alert saja tidak dobel berlebihan. Kebijakan Bugcrowd Statuspage, Kiteworks, dan Web.com juga searah, self XSS ditolak, alert dasar tidak cukup, dan XSS di builder yang memang boleh HTML tidak dibayar. Meta scope sandboxed domain seperti fbrell.com dan fbsbx.com di luar scope, itu batas konteks yang searah kasus Shopify preview. Kasus private program informative karena payload harus diketik manual dan klik hasil search tidak dihitung karena nama programnya disembunyikan.
