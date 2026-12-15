# Riset pembanding negatif auth bypass, 15 Des 2026

## Angka dulu

Pembanding negatif terhitung 12 kasus, semuanya HackerOne. Statusnya Informative 6 kasus dan Duplicate 6 kasus. Bugcrowd, Intigriti, YesWeHack, Google VRP, Microsoft MSRC, dan Meta ikut dicari, tetapi alasan triager per kasus yang terbaca dari sumber yang dibuka tidak cukup untuk dihitung, jadi tidak ada kasus dari platform itu yang dimasukkan. Policy program yang mencantumkan pre account takeover atau host header sebagai tidak memenuhi syarat dipakai hanya sebagai konteks batas, bukan kasus terhitung.

Untuk kasus Duplicate, alasan yang dicatat sebatas yang terbaca, yaitu isu yang sama sudah dilacak program. Detail triager yang tidak terbaca tidak dikarang.

## Tema identitas email dan OAuth yang spekulatif

### 1. Reddit, OAuth dan registrasi email sama diklaim takeover
Program Reddit. Platform HackerOne. Disclosed 18 May 2023. Status akhir Informative.
URL asli https://hackerone.com/reports/1815463
Alasan triager ringkasnya, perilaku itu tidak memberi risiko konkret yang bisa dieksploitasi sendiri karena bergantung korban disocial engineering, penyerang harus registrasi sebelum korban, dan penyerang tidak bisa tahu korban akan registrasi atau tidak. Langkah yang ditunjukkan hanya membuat akun terpisah dengan email sama, bukan login sebagai akun existing.
Mirip pola email belum terverifikasi dipercaya. Pelajaran batasnya, takeover harus terbukti pada akun existing, bukan akun baru yang mirip, dan prasyarat korban signup belakangan membuat klaim spekulatif.

## Tema halaman terbuka tanpa data dan tanpa manipulasi akun

### 2. Tennessee Valley Authority, halaman profile dan reset password terbuka tanpa autentikasi
Program Tennessee Valley Authority. Platform HackerOne. Disclosed 30 Nov 2023. Status akhir Informative.
URL asli https://hackerone.com/reports/2213337
Alasan triager ringkasnya, tidak ada risiko keamanan signifikan karena data sensitif tidak bisa diambil dan akun user lain tidak bisa dimanipulasi. Program membuka peluang evaluasi ulang bila ada skenario eksploitasi praktis.
Mirip pola jalur tanpa autentikasi. Pelajaran batasnya, halaman yang terbuka saja belum auth bypass yang dibayar, harus ada data, sesi, atau perubahan akun yang terbukti.

### 3. Hiro, prompt backup keychain dilewati oleh pemiliknya sendiri
Program Hiro. Platform HackerOne. Disclosed 31 Oct 2025. Status akhir Informative.
URL asli https://hackerone.com/reports/304073
Alasan vendor ringkasnya, prompt itu hanya pengingat backup milik user sendiri di sisi client. Melewatinya hanya membahayakan keychain user itu sendiri atas kehendaknya, bukan menembus autentikasi server atau akun orang lain.
Mirip pola cek client side dilewati. Pelajaran batasnya, bypass pengingat lokal milik sendiri bukan batas keamanan lintas pihak.

### 4. curl, identity leakage lewat connection reuse dianggap urusan dokumentasi
Program curl. Platform HackerOne. Disclosed 31 Mar 2026. Status akhir Informative.
URL asli https://hackerone.com/reports/3636244
Alasan vendor ringkasnya, report ditutup informative sambil dokumentasi diperbarui karena laporan itu. Klaimnya adalah transfer tanpa identitas client bisa memakai ulang koneksi yang terautentikasi identitas lain dalam proses aplikasi yang sama.
Mirip pola bukti autentikasi transport dipakai ulang lintas konteks. Pelajaran batasnya, pada library, vendor bisa menilai pemakaian ulang koneksi sebagai tanggung jawab aplikasi pemakai dan dokumentasi, jadi bukti harus menunjukkan batas yang dijanjikan library itu sendiri.

## Tema host header dan reset yang duplikat atau urusan konfigurasi

### 5. Concrete CMS, host header password reset link hijack
Program Concrete CMS. Platform HackerOne. Disclosed 12 Jan 2018. Status akhir Duplicate.
URL asli https://hackerone.com/reports/301592
Alasan yang terbaca, isu yang sama sudah dilacak dari report sebelumnya dan dianggap bisa selesai dengan konfigurasi webserver atau force canonical host.
Mirip pola bukti reset terkirim ke pihak yang salah. Pelajaran batasnya, host header reset sering gugur duplikat atau konfigurasi, dan korban masih harus membuka link hasil racun.

### 6. Enjin, host header injection berujung account takeover
Program Enjin. Platform HackerOne. Disclosed 15 Oct 2024. Status akhir Duplicate.
URL asli https://hackerone.com/reports/1623672
Alasan yang terbaca sebatas status duplikat, yaitu isu yang sama sudah dilacak program. Detail triager lain tidak terbaca dari sumber yang dibuka.
Mirip pola bukti reset terkirim ke pihak yang salah. Pelajaran batasnya, kelas host header reset sudah ramai dan peluang duplikatnya tinggi.

### 7. UPchieve, full account takeover lewat reset password
Program UPchieve. Platform HackerOne. Disclosed 14 May 2021. Status akhir Duplicate.
URL asli https://hackerone.com/reports/1175081
Alasan yang terbaca sebatas status duplikat, yaitu jalur reset yang sama sudah dilacak program. Detail triager lain tidak terbaca dari sumber yang dibuka.
Mirip pola recovery memberi hak ubah akun. Pelajaran batasnya, mekanisme reset yang umum harus dibedakan dari report yang sudah masuk lebih dulu.

## Tema syarat 2FA program dan sesi lama yang duplikat atau informasional

### 8. HackerOne, bypass syarat 2FA lewat collaborator undangan
Program HackerOne. Platform HackerOne. Disclosed 11 Jul 2024. Status akhir Duplicate.
URL asli https://hackerone.com/reports/2571981
Alasan yang terbaca, report MFA yang didisclose program kebanyakan duplikat atau informasional untuk transparansi dan mencegah duplikat berikutnya, dan kasus ini berstatus duplikat.
Mirip pola jalur sibling melewati cek faktor. Pelajaran batasnya, syarat 2FA program bukan MFA login korban, dan varian sesudah kasus embed form yang dibayar cepat menjadi duplikat.

### 9. HackerOne, bypass 2FA lewat deactivation dan password reset
Program HackerOne. Platform HackerOne. Disclosed 11 Jul 2024. Status akhir Duplicate.
URL asli https://hackerone.com/reports/2543342
Alasan yang terbaca sebatas status duplikat pada kelompok disclosure MFA program. Detail triager per kasus tidak terbaca dari sumber yang dibuka.
Mirip pola recovery melewati faktor kedua. Pelajaran batasnya, reset dan deaktivasi yang mengembalikan akun ke keadaan tanpa faktor harus dibuktikan sebagai jalur baru, bukan varian yang sudah dilacak.

### 10. HackerOne, OTP 2FA bisa dipakai ulang
Program HackerOne. Platform HackerOne. Disclosed 11 Jul 2024. Status akhir Duplicate.
URL asli https://hackerone.com/reports/2529780
Alasan yang terbaca sebatas status duplikat pada kelompok disclosure MFA program. Detail triager per kasus tidak terbaca dari sumber yang dibuka.
Mirip pola kode pendek diterima salah. Pelajaran batasnya, OTP reusable saja belum cukup, harus terbukti kode lama membuka sesi atau aksi sensitif yang belum pernah diselesaikan.

### 11. HackerOne, 2FA bypass lewat cookie bocor
Program HackerOne. Platform HackerOne. Disclosed 11 Jul 2024. Status akhir Informative.
URL asli https://hackerone.com/reports/2479622
Alasan yang terbaca, kelompok report MFA program ini didisclose terutama sebagai duplikat atau informasional, dan kasus cookie bocor ini berstatus informasional. Detail triager per kasus tidak terbaca dari sumber yang dibuka.
Mirip pola token sesi dipakai ulang. Pelajaran batasnya, sesi yang sudah bocor dianggap prasyarat yang menghabiskan dampak, faktor kedua tidak dinilai gagal hanya karena cookie hasil login penuh dipakai lagi.

### 12. HackerOne, bypass syarat 2FA saat claim bounty
Program HackerOne. Platform HackerOne. Disclosed 11 Jul 2024. Status akhir Informative.
URL asli https://hackerone.com/reports/2528919
Alasan yang terbaca, kelompok report MFA program ini didisclose terutama sebagai duplikat atau informasional, dan kasus claim bounty ini berstatus informasional. Detail triager per kasus tidak terbaca dari sumber yang dibuka.
Mirip pola jalur sibling melewati cek faktor. Pelajaran batasnya, melewati syarat administratif program dihargai jauh di bawah melewati MFA login akun korban, dan sesudah kasus pertama dibayar variannya cepat informasional.
