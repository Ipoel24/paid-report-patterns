# Cadangan business logic

File ini menampung pola lemah dan pola yang tersaring dari file utama. Kartu lemah buktinya di bawah 5 report asli yang terbaca penuh, jadi tidak boleh jadi dasar keputusan hunt atau argumen rebuttal. Pola dua akun dan pola IDOR atau BOLA tinggal di sini selama aturan solo dan aturan jauhi IDOR BOLA masih berlaku.

## Lemah. Kupon bergantian menembus cek duplikat

Lesson business logic menyebut cek duplikat yang hanya membandingkan kode baru dengan kode terakhir, sehingga dua kode sah yang dipakai bergantian bisa menumpuk melewati subtotal. Bukti report asli yang terbaca penuh untuk bentuk persis ini belum cukup. Yang ditemukan adalah writeup challenge Intigriti, yaitu lingkungan latihan yang memang dibuat rentan, bukan program berbayar. Karena itu pola ini lemah di cadangan, walaupun teknik bergantian tetap masuk checklist kartu 2 di file utama.

Sumber lesson: https://bugbounty.wiki/lessons/business-logic

## Lemah. Kupon ongkir gratis dipakai ulang tanpa batas

Ada report AWS VDP soal kode promosi ongkir yang bisa dipakai ulang di banyak pesanan. Halaman report aslinya kena batas permintaan saat dibuka, jadi yang terbaca hanya ringkasan sekunder dan daftar report. Itu belum memenuhi syarat baca report asli, jadi pola ini tidak dipakai menguatkan kartu 2 dan ditandai lemah di sini.

Report asli yang belum terbaca penuh: https://hackerone.com/reports/3426839

## Lemah. Harga arsip lama dipakai lagi di tautan pembayaran

Ada report Stripe soal pembayaran memakai harga yang sudah diarsipkan dengan mengubah request pembuatan halaman pembayaran. Halaman yang terbaca hanya judul dan linimasa, isi pembuktiannya tidak tampil. Tanpa isi report, pola ini belum bisa dihitung sebagai bukti kuat dan tinggal lemah di cadangan. Bentuknya tetap layak diuji lewat checklist kartu 3 soal benda lama yang dipakai lagi.

Report asli yang isinya belum terbaca: https://hackerone.com/reports/1328278

## Lemah. Fitur premium diakses pengguna nonpremium

Ada report Curve soal pengguna nonpremium mengakses fitur premium yang disebut di daftar sekunder dengan bounty di atas 1.000 dolar AS. Halaman report aslinya kena batas permintaan saat dibuka, jadi mekanisme dan buktinya belum terverifikasi dari sumber asli. Pola ini lemah di cadangan sampai reportnya terbaca.

Report asli yang belum terbaca: https://hackerone.com/reports/672487

## Lemah. Rate limit reset password dan OTP

Lesson business logic mencatat banyak report rate limit dan lockout, termasuk reset password tanpa throttling dan header forwarding yang dipercaya sebagai identitas client. Di ronde ini belum ada 5 report asli pola itu yang dibaca penuh, dan dampaknya sering berhenti di spam email atau tebakan kode tanpa bukti pengambilalihan. Karena itu pola ini lemah di cadangan, bukan kartu kuat.

Sumber lesson: https://bugbounty.wiki/lessons/business-logic

## Tersaring dua akun. Konfirmasi email dilewati lalu akun orang lain diambil

Pola ini kuat secara dampak tetapi butuh korban dan akun kedua, jadi tersaring dari file utama. Contohnya report Shopify soal konfirmasi email yang bisa dilewati lalu dipakai mengambil alih toko pemilik lain, dan report Mattermost soal kode OTP akun lain yang dipakai memverifikasi email yang tidak dimiliki. Keduanya hanya terbaca dari potongan hasil pencarian di ronde ini, jadi selain tersaring, buktinya di sini juga belum penuh.

Alasan saring: butuh dua akun dan menyentuh akun orang lain, di luar fokus solo satu akun.

Contoh: https://hackerone.com/reports/791775 dan https://hackerone.com/reports/1443211

## Tersaring banyak akun. Trial diulang dengan alias email

Alias email dengan tanda plus atau titik membuat satu inbox terlihat seperti banyak pengguna baru, sehingga trial dan kuota pengguna baru bisa diulang. Pola ini tersaring karena butuh banyak akun dan banyak program menilai trial abuse sebagai risiko yang diterima kecuali skalanya besar dan kerugiannya jelas. Di ronde ini buktinya juga hanya dari daftar sekunder, jadi lemah sekaligus tersaring.

Alasan saring: butuh banyak akun, bukan solo satu akun.

## Catatan IDOR atau BOLA

Di kelas ini tidak ada kartu IDOR atau BOLA yang dibangun. Satu report Acronis berjudul IDOR, tetapi isinya manipulasi harga pada pesanan sendiri, jadi masuk kartu 1 file utama dan bukan pola IDOR. Pola objek milik orang lain tetap di cadangan sesuai aturan jauhi IDOR BOLA.
