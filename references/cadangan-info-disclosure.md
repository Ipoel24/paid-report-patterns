# Cadangan info disclosure

File ini menampung pola lemah dan pola tersaring. Isinya tidak boleh jadi dasar keputusan hunt atau argumen rebuttal sebelum buktinya mencapai syarat kartu kuat, yaitu minimal 5 report asli, minimal 3 program berbeda, dan minimal 1 berbayar nominal jelas.

## Lemah. Beda redaksi antar jalur API, satu jalur placeholder dan jalur lain plaintext

Status lemah. Dari 17 report asli yang dibaca untuk kelas ini, contoh persis pola ini nol. Belum ditemukan report yang membandingkan jalur pertama yang menampilkan placeholder atau samaran secret dengan jalur kedua yang menampilkan secret yang sama dalam bentuk plaintext ke pihak tidak berhak. Karena itu pola ini tidak naik jadi kartu kuat, walau fokus hunt kita menyebutnya.

Bukti tetangga yang terbaca ada 3, tetapi bentuknya beda saringan antar jalur, bukan beda redaksi secret.

* HackerOne. Halaman HTML report publik bersih, varian JSONnya memuat email, telepon, kode cadangan OTP, dan token internal pelapor. 25000 dolar AS. https://bugbounty.wiki/r/security-the-reports-id-json-endpoint-discloses-potentially-sensitive-user-attr
* Meta. Aplikasi Instagram menyatakan email dan tanggal lahir tidak pernah terlihat pengguna lain, tampilan pesan Business Suite menampilkannya. 13125 dolar AS menurut daftar report kelas ini. https://bugbounty.wiki/r/meta-facebook-this-is-how-i-was-able-to-view-anyones-private-email-and-birthday-on-i
* Meta. Prompt penambahan email menjanjikan hanya pemilik yang melihat, visibilitas tersimpan justru untuk teman. Total 18250 dolar AS untuk 3 report terkait. https://bugbounty.wiki/r/meta-facebook-a-facebook-bug-that-exposes-email-phone-number-to-your-friends

Yang dibutuhkan untuk menaikkan pola ini. Minimal 5 report asli yang masing masing menunjukkan perbandingan dua jalur untuk secret yang sama, minimal 3 program, dan minimal 1 nominal jelas. Sampai itu terkumpul, perbandingan placeholder lawan plaintext hanya boleh dipakai sebagai sinyal curiga saat hunt, bukan sebagai klaim pola terbukti dibayar.

## Tersaring. Dua akun dan IDOR atau BOLA

Status tersaring, bukan lemah. Alasan saring adalah aturan solo only dan aturan jauhi IDOR BOLA yang masih berlaku. Pola ini disimpan, tidak dihapus, dan bisa dibuka lagi bila aturan itu berubah.

Contoh yang dibaca 1 writeup. Akun partner yang baru dibuat membuka endpoint daftar edit request dan menerima data bank serta dokumen KYC milik partner lain, jumlah totalnya 49288, dan response bootstrap memuat kunci akun penyimpanan cloud dalam bentuk plaintext. Writeup menyebut reportnya dibayar dan diperbaiki, tetapi nominal tidak diceritakan di halaman yang dibaca. https://bugbounty.wiki/r/writeups-how-i-walked-into-a-fashion-apps-seller-vault-with-limit-5000

Catatan batas dengan kartu kuat. Kartu response berlebihan di file utama hanya memuat kasus satu akun penyerang yang menerima data sensitif tanpa mengganti ID objek milik akun lain. Begitu pembuktian berubah menjadi ganti ID, enumerasi objek akun lain, atau perbandingan dua akun buatan sendiri, kasusnya pindah ke cadangan ini.

## Lemah. Visibilitas bawaan tidak sesuai janji antarmuka

Status lemah sebagai pola tersendiri. Bukti yang dibaca 1 writeup dari 1 program, walau di dalamnya ada 3 report terkait dengan total 18250 dolar AS. Belum mencapai 5 report asli dari 3 program untuk pola ini sendiri.

Isi polanya. Pengguna menambah email atau nomor telepon, antarmuka menjanjikan hanya pemilik yang melihat, tetapi visibilitas tersimpan untuk teman. Perbaikan pertama menutup jalur awal, jalur pemulihan akun yang lain masih menghasilkan visibilitas yang sama. https://bugbounty.wiki/r/meta-facebook-a-facebook-bug-that-exposes-email-phone-number-to-your-friends

Nilai pakainya sekarang hanya sebagai pengingat memeriksa janji antarmuka melawan nilai tersimpan, dan memeriksa jalur pemulihan sesudah perbaikan. Bukan kartu kuat.

## Bukan kartu. Header versi, stack trace tanpa data, dan metadata saja

Status bukan pola bayaran. Ini batas informasional kelas ini.

Lesson mencatat header Server dan X Powered By yang menyebut versi persis, halaman error yang mencetak jalur file, dan metadata sejenis sebagai bentuk paling lemah. Header versi lemah bila berdiri sendiri. Ia menguat hanya bila dikaitkan ke kerentanan yang dikenal pada versi itu atau host yang sama membuka data lain. Daftar direktori aset publik dan versi banner di host di luar scope disebut lesson sebagai contoh yang tidak valid.

Statistik lesson untuk label Informational adalah 165 report, 5 menunjukkan bayaran, median 500 dolar AS, tertinggi 2500 dolar AS. Untuk label Low ada 911 report, 100 menunjukkan bayaran, median 480 dolar AS. Angka itu menunjukkan versi metadata saja sesekali dibayar kecil, tetapi tidak cukup untuk kartu pola dan tidak boleh dijanjikan sebagai dampak.

## Tersaring di luar fokus. Memory disclosure kernel dan browser

Status tersaring karena di luar fokus solo web kelas ini. Lesson menunjukkan porsi besar report kelas ini berasal dari parser native, kernel, driver, dan browser engine yang membocorkan isi memori atau alamat. Pola itu tidak dikerjakan di angkatan ini dan tidak ada kartu yang dikarang untuknya. Bila fokus hunt berubah ke target native, pola ini perlu bacaan report aslinya sendiri sebelum dipakai.
