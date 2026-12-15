# Proses info disclosure

Catatan ini hanya untuk writeup dan report yang menceritakan prosesnya. Kolom yang tidak ada di sumbernya ditulis tidak diceritakan. Jangan mengarang sinyal atau jalan buntu yang tidak ada.

Ringkasan hitungan. 10 catatan proses. Jalan buntu terisi 5, jalan buntu kosong 5.

## Meta. Token aplikasi Instagram di bundle Bloks

Sumber https://bugbounty.wiki/r/meta-facebook-instagram-app-access-token

* Titik awal. Layar ulasan produk di toko Instagram yang dirender lewat Bloks, termasuk alur unggah foto ulasan.
* Sinyal curiga. String Base64 di bundle sesudah didecode memuat nilai berbentuk token, dan header otorisasi pada request unggah tidak mengikuti pola token klien yang lemah.
* Langkah pembuktian. Decode string bundle, kenali token aplikasi dari bentuknya, lalu satu panggilan yang tidak merusak ke endpoint peran aplikasi yang mengembalikan daftar pengguna berperan admin atau developer. Sesudah itu report dikirim, peneliti disuruh berhenti menyentuh token, lalu varian dicari dengan fuzzing bundle saudara dan ditemukan token tambahan.
* Jalan buntu. tidak diceritakan

## ASP. Membaca secret lewat endpoint unduhan

Sumber https://bugbounty.wiki/r/writeups-reading-asp-secrets-for-17-000

* Titik awal. Endpoint unduhan dokumen bantuan dengan parameter nama file yang terenkripsi, sehingga awalnya terlihat tidak bisa diubah.
* Sinyal curiga. Endpoint yang sama muncul di bagian lama situs dengan nama file terbaca biasa, dan meminta file handler itu sendiri mengembalikan kode sumbernya.
* Langkah pembuktian. Fuzzing satu posisi karakter untuk melewati blokir traversal, membaca file handler lain, mengambil DLL dari folder bin dan memulihkan kode sumbernya, membaca web.config yang memuat kredensial Azure Key Vault, lalu memakai kredensial itu untuk mendaftar secret di vault.
* Jalan buntu. Terisi. Dua titik berturut untuk traversal ditolak dengan 400, dan file code behind berakhiran aspx.cs tidak bisa diakses. Jalan keluarnya karakter sisipan di antara titik yang diabaikan endpoint, dan file handler berakhiran ashx yang ternyata bisa dibaca.

## ServiceNow. Basis pengetahuan perusahaan terbuka tanpa login

Sumber https://bugbounty.wiki/r/writeups-multiple-information-exposed-due-to-misconfigured-service-now-itsm-ins

* Titik awal. Alamat artikel basis pengetahuan pada instans ServiceNow perusahaan pelanggan.
* Sinyal curiga. Halaman utama instans mengalihkan ke penyedia identitas perusahaan, tetapi alamat artikel menjawab langsung tanpa login. Nomor artikel juga berpola tetap dengan empat digit terakhir yang bisa ditebak.
* Langkah pembuktian. Pindai subdomain instans, saring perusahaan yang punya program bug bounty, enumerasi empat digit nomor artikel, lalu pilah response dari ukuran dan kata kunci seperti password, internal, credentials, dan confidential. Isi yang ditemukan antara lain prosedur internal, kata sandi dan token domain internal, lampiran konfigurasi, dan data pribadi pelanggan.
* Jalan buntu. Terisi. Sebagian perusahaan menilai paparan di instansnya risiko yang diterima karena tidak ada data sensitif, jadi jalur terbuka saja tidak selalu jadi temuan berbayar.

## Google. Email kreator YouTube lewat flag tersembunyi

Sumber https://bugbounty.wiki/r/google-disclosing-youtube-creator-emails-for-a-20k-bounty

* Titik awal. Tab Earn di YouTube Studio dan endpoint API yang meminta data channel dengan mask field.
* Sinyal curiga. Mengirim tipe parameter yang salah membuat API mengembalikan pesan error yang menyebut nama field internal dan tipe yang diharapkan. Mask field sensitif untuk channel orang lain sendiri ditolak 403, jadi permukaan yang terlihat tampak terjaga.
* Langkah pembuktian. Ubah pesan error menjadi skema request dengan alat req2proto, temukan flag includeSuspended di luar mask, nyalakan flag itu untuk channel target sampai response memuat ID pemilik konten, lalu selesaikan ID itu menjadi email lewat API Content ID melalui API Explorer dengan akun channel termonetisasi.
* Jalan buntu. Terisi. Flag criticalRead tidak berpengaruh terlihat, dan panggilan langsung ke API Content ID dari proyek cloud biasa ditolak 403. Jalan keluarnya API Explorer menerima akun pemilik konten jenis IVP.

## Twitter. Registry Docker Vine yang publik

Sumber https://bugbounty.wiki/r/twitter-s-vine-source-code-dump-10080

* Titik awal. Recon subdomain Vine, salah satu sumbernya mengembalikan host docker.vineapp.com.
* Sinyal curiga. Host itu menjawab publik dengan tulisan yang menyatakan registry itu privat. Kalau memang privat, kenapa menjawab orang luar.
* Langkah pembuktian. Cari tahu versi API registry, daftar image lewat endpoint pencarian sampai terlihat lebih dari 80 image, tarik image yang namanya mirip web root, jalankan dan periksa isinya sampai terlihat kode sumber utuh beserta kunci API dan secret pihak ketiga.
* Jalan buntu. Terisi. Endpoint image versi terbaru tidak mengembalikan hasil berguna karena registry memakai API versi lama. Jalan keluarnya membaca dokumentasi API versi lama itu.

## Meta. Email dan telepon terlihat teman walau dijanjikan hanya pemilik

Sumber https://bugbounty.wiki/r/meta-facebook-a-facebook-bug-that-exposes-email-phone-number-to-your-friends

* Titik awal. Berita kebocoran besar data pengguna Facebook membuat peneliti mengganti email akunnya sendiri sebagai langkah jaga jaga.
* Sinyal curiga. Prompt penambahan email menjanjikan hanya pemilik yang melihat email di profil, tetapi sesudah konfirmasi visibilitasnya untuk teman.
* Langkah pembuktian. Ulangi di email, periksa nomor telepon dan menemukan pola sama, laporkan, lalu sesudah perbaikan pertama coba jalur pemulihan akun disavow dan menemukan visibilitas yang sama lagi. Sesudah itu endpoint lain dengan bawaan yang sama dicari sampai tim keamanan menyuruh berhenti.
* Jalan buntu. Terisi. Perbaikan pertama menutup jalur penambahan email awal, jadi jalur itu tidak lagi membuktikan apa apa. Jalan keluarnya jalur disavow yang belum tertutup.

## Meta. Email pribadi Instagram tampil di Business Suite

Sumber https://bugbounty.wiki/r/meta-facebook-this-is-how-i-was-able-to-view-anyones-private-email-and-birthday-on-i

* Titik awal. Membalas pesan teman dari Business Suite dengan akun Instagram yang terhubung ke Facebook Page.
* Sinyal curiga. Email teman tampil di pojok jendela percakapan, padahal dokumentasi Instagram menyatakan email tidak pernah terlihat pengguna lain. Percakapan teman kedua menunjukkan hal yang sama.
* Langkah pembuktian. Uji akun uji privat dan emailnya tetap tampil. Uji akun yang hanya menerima pesan dari pengikut, pesan tidak terkirim tetapi jendela percakapan tetap membuka emailnya. Saat memeriksa perbaikan email, tanggal lahir ditemukan bocor dari tempat yang sama.
* Jalan buntu. tidak diceritakan

## Fashion app. Data bank dan KYC partner lain dari akun baru

Sumber https://bugbounty.wiki/r/writeups-how-i-walked-into-a-fashion-apps-seller-vault-with-limit-5000

* Titik awal. Akun partner penjual yang baru dibuat di portal dengan pendaftaran terbuka, proxy dibiarkan berjalan saat dashboard dimuat.
* Sinyal curiga. Request daftar edit request tidak membawa ID penjual dan akunnya baru berumur lima menit, jadi daftarnya seharusnya kosong. Response justru berisi edit request partner lain, kebanyakan soal info keuangan.
* Langkah pembuktian. Naikkan batas halaman sampai total data terlihat 49288, baca response bootstrap dan temukan kunci akun penyimpanan cloud plaintext, lalu buktikan akses tulis dengan mengunggah, membaca, dan menghapus satu file uji milik sendiri tanpa menyentuh dokumen asli.
* Jalan buntu. tidak diceritakan

## Tesla. Arsip konfigurasi di direktori terbuka

Sumber https://bugbounty.wiki/r/tesla-config-files-with-vpn-pre-shared-key-and-other-credentials-in-them

* Titik awal. Enumerasi direktori pada server nginx milik Tesla yang indeks direktorinya aktif.
* Sinyal curiga. Di folder unggahan script internal ada arsip zip yang bisa diunduh.
* Langkah pembuktian. Buka isi arsip dan daftar jenis materialnya, yaitu kata sandi RADIUS, kata sandi admin perangkat jaringan, kata sandi WiFi toko, kunci bersama VPN korporat, dan data keuangan real estat. Report tidak menunjukkan kredensial itu dipakai.
* Jalan buntu. tidak diceritakan

## Snapchat. Dashboard Grafana produksi untuk tamu

Sumber https://bugbounty.wiki/r/snapchat-access-to-multiple-production-grafana-dashboards

* Titik awal. Fuzzing pola alamat proyek terkait Snapchat.
* Sinyal curiga. Instans Grafana yang ditemukan bisa dimasuki sebagai pengguna tamu.
* Langkah pembuktian. Masuk sebagai tamu dan temukan ratusan dashboard produksi berisi metrik perusahaan yang rahasia. Report juga menyebut satu modul custom rentan SQL injection, tanpa rincian parameter atau buktinya.
* Jalan buntu. tidak diceritakan
