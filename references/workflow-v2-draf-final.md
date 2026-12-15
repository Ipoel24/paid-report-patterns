# Workflow versi 2 draf final untuk dites

Workflow versi 2, penyempurnaan workflow awal. Recon sebelum inventaris permukaan mengikuti references/recon-mapping.md tahap 1 sampai 16, scope dan fee dulu, pasif sebelum aktif, prioritas permukaan diskor, snapshot dan catatan cakupan dikunci tiap sesi.

## Prinsip utama

Sebab utama kegagalan yang mau diperbaiki adalah tidak adanya paksaan menyapu permukaan secara sistematis. Kartu pola yang sempit adalah gejala tambahan, bukan diagnosis utama. Karena itu perubahan inti versi 2 adalah inventaris permukaan wajib dan catatan cakupan. Kartu pola dan invariant tidak boleh menutupi apakah perubahan inti itu bekerja.

## Alokasi waktu

Alokasi memakai persentase, bukan menit tetap, karena ukuran repo dan subsistem bisa sangat berbeda.

1. Inventaris permukaan 15 persen.
2. Sapuan permukaan prioritas tinggi 55 persen.
3. Pendalaman lead terbaik 20 persen.
4. Sapuan sibling, verifikasi, dan kunci jawaban 10 persen.

Pada batas 60 menit, angka awalnya 9 menit inventaris, 33 menit sapuan, 12 menit pendalaman, dan 6 menit penutup. Persentase boleh digeser bila inventaris membuktikan permukaan jauh lebih kecil atau jauh lebih besar, tetapi pergeseran dan alasannya dicatat.

## Tahap recall

### 1. Inventaris permukaan

Petakan entrypoint, batas autentikasi dan otorisasi, pembuatan dan perubahan objek, penetapan role dan permission, pengembalian secret, transisi state, parser dan wrapper, permukaan async dan race, webhook dan worker dan callback antar server, serta cache dan key yang melintasi tenant.

Permukaan diberi peringkat dari jangkauan penyerang, selisih privilege, perubahan terbaru, dan kompleksitas logika. Peringkat ini dikunci sebelum pendalaman supaya urutan kerja tidak berubah ikut temuan.

### 2. Catatan cakupan

Catatan cakupan berisi permukaan, file dan fungsi yang sudah dicek, kata pencarian yang dipakai, sibling yang sudah dibandingkan, sink yang tersentuh, jalan buntu, dan bagian yang belum dicek. Permukaan tidak dianggap selesai hanya karena satu lead ditemukan atau satu jalur terlihat aman.

### 3. Sapuan invariant

Invariant adalah lensa buat mencari, bukan daftar wajib yang harus tercentang semua di tiap permukaan. Inventaris yang menjaga keluasan pencarian. Invariant hanya alat baca saat sapuan, dipilih sesuai bentuk permukaan yang sedang dibaca. Hunter tidak boleh menghabiskan waktu menyentuh sembilan invariant di permukaan yang jelas tidak relevan, dan catatan cakupan tidak dinilai dari banyaknya invariant yang tercentang.

1. Siapa boleh menetapkan field otoritatif.
2. Siapa boleh menembus batas akun, tenant, project, atau role.
3. Secret mengalir ke sink mana.
4. State apa yang bisa berubah bersamaan tanpa kunci atau transaksi.
5. Parser mana yang menafsirkan input berbeda dari guard.
6. Sibling handler mana yang perilakunya tidak konsisten.
7. Webhook, worker, dan callback antar server mempercayai identitas atau payload dari mana.
8. Cache dan key apa yang tidak menyertakan batas tenant atau akun.
9. Request apa yang membawa nilai yang seharusnya ditentukan server.

### 4. Operator pencarian

Enumerasi writer dan reader field sensitif. Bandingkan sibling handler. Telusuri input client sampai sink. Cari cek yang hanya ada di satu jalur. Cari update state yang membaca lalu menulis terpisah. Cari wrapper yang meneruskan metode tanpa guard yang sama. Cari callback yang mempercayai payload tanpa verifikasi asal. Cari cache key yang tidak memuat tenant atau akun.

### 5. Cek kartu singkat di akhir tiap permukaan

Sesudah satu permukaan disapu, cek kartu pola yang relevan secara singkat untuk variant hunt dan bentuk bukti. Kartu tidak menjadi pintu masuk dan tidak menentukan permukaan pertama.

## Tahap presisi

Lead terbaik masuk hipotesis dampak, cek novelty, tangga pembuktian, rebuttal triager, dan kalimat bayar. Gerbang ini tidak dipakai membunuh eksplorasi pada tahap recall. Kandidat yang rebuttalnya hanya bisa dijawab asumsi dibuang. Kandidat yang dampaknya baru mekanisme belum layak draf.

## Aturan pindah dan berhenti

Bila permukaan tidak menunjukkan sink atau batas yang bisa ditembus dalam alokasinya, hunter pindah ke peringkat berikutnya dan mencatat alasan pindah. Bagian penutup wajib menyapu sibling dari mekanisme terkuat, memverifikasi lead terkuat, dan mengunci catatan cakupan.

## Charter, sel cakupan, dan rotasi lensa

Pecah mode dalam jadi charter thread, bukan daftar kelas bug. Formatnya jelajahi permukaan X dengan aktor dan state Y untuk menemukan risiko Z. Tiap sel cakupan berisi charter, aktor, state awal, entrypoint, hasil yang diharapkan, probe, oracle, status, bukti, dan pemicu kunjungan ulang. Status hanya belum dicek, normal, ditolak benar, anomali, terblokir, atau dipotong dengan alasan. Sel ditolak benar tidak dicek ulang kecuali pemicu baru, diff kode, aktor baru, state baru, sibling baru, gadget chain baru, atau perubahan scope.

Kuota charter anti pola mengurung: minimal satu charter dari model produk dan aliran uang, satu dari delta perubahan atau permukaan terlupakan, maksimal satu dari varian pola lama sebelum dua charter pertama selesai. Tiap charter satu lensa utama, struktur, fungsi, data, interface, platform, operasi, atau waktu. Dua sesi berturut hanya kelas sama tanpa anomali baru, sesi berikut wajib ganti lensa dan permukaan, bukan ganti payload. Sumber https://www.satisfice.com/blog/archives/5214

Snapshot delta recon: simpan host hidup, route JS, route traffic UI, route skema, versi teknologi. Selisih route JS yang tidak dipanggil UI, route traffic yang tidak ada di JS atau skema, dan host atau route baru dibanding snapshot lama jadi baris inventaris sendiri. Recon selesai saat 5 sampai 10 permukaan bisa dijelaskan kenapa dipilih. Sumber https://ofjaaah.com/en/blog/recon-bug-bounty

## Matriks otorisasi, auth, dan state

Permukaan terautentikasi: matriks aktor kali fitur kali data ditulis sebelum probe, izin yang diharapkan diisi sebelum request. Probe ubah hanya aktor, cek status, body, dan state akhir dibaca ulang sebagai pemilik sah. Respons 403 yang tetap menyimpan perubahan adalah anomali. Fokus function level, property level, tenant, export, bulk, transisi state. Sumber https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html

Tabel replay siklus hidup auth: token lama akun tes sendiri direplay sesudah MFA, reset, ganti password, ganti email, role berubah, logout. Catat token lama masih hidup, token baru berputar, reset bisa dipakai ulang, reset terikat akun benar, validasi token diulang saat submit. Sumber https://portswigger.net/web-security/authentication/other-mechanisms

Flow uang, kuota, undangan, verifikasi, persetujuan: gambar state dan transisi sah, uji lompat langkah, ulang langkah, kembali ke langkah lama, putus di tengah, dua transisi bersamaan, kriteria berubah sesudah keuntungan diberikan. Hapus satu parameter dalam satu waktu dan kirim nilai negatif, nol, sangat besar, tipe salah. Ikuti flow sampai selesai. Sumber https://portswigger.net/web-security/logic-flaws/examples/

Oracle benchmark sebelum mutasi: baseline normal dicatat status, body penting, timing, email atau webhook keluar, state akhir. Ubah tepat satu variabel, bandingkan deviasi termasuk efek orde kedua. Race pakai predict, probe, prove, kecilkan jadi pasangan request minimal. Anomali tanpa baseline sinyal lemah, bukan lead. Sumber https://portswigger.net/web-security/race-conditions

## Varian dan sidik jari root cause

Tulis root cause sebagai sumber, sink, guard yang hilang. Pencarian persis wajib mengenai contoh asal dulu, bila tidak, pemahaman pola salah. Longgarkan satu elemen per putaran, baca semua hasil baru, berhenti saat mayoritas noise lalu tambah pengecualian guard benar. Patch dinilai correct dan comprehensive terpisah, patch yang hanya memblokir jalur PoC adalah target varian prioritas. Sumber https://projectzero.google/2022/06/2022-0-day-in-wild-exploitationso-far.html

Sidik jari novelty sebelum draf lima baris: root cause, komponen, guard yang hilang, perbaikan yang menutupnya, apakah perbaikan sama menutup laporan lama atau sibling. Instance yang trivial sesudah pola lama diketahui dan perbaikan sama jangan jadi laporan terpisah, gabungkan peta instance atau buang. Investigasi unik atau konteks eksploitasi beda ditulis di paragraf pertama draf. Sumber https://docs.hackerone.com/en/articles/8369826-detailed-platform-standards

Lead dampak belum cukup dicatat primitifnya, memberi apa dan butuh apa, cari pasangan gadget di inventaris dengan batas waktu chain jelas. Pasangan tidak ketemu, lead parkir dengan pemicu kunjungan ulang, bukan didraf dan bukan dibuang diam diam.

## Checklist positif palsu dan jangan lapor

Kandidat gugur sebelum draf bila satu saja terbukti. Perilaku didokumentasikan sebagai fitur atau known issue program. Aktor yang dibutuhkan admin penuh, pemilik objek itu sendiri, atau konfigurasi langka nondefault tanpa jalan realistis mencapainya. Dampak berhenti di callback, timing, error, atau penanda synthetic tanpa data atau aksi melintasi batas. Kontrol batas ternyata menolak dan state akhir tidak berubah saat dibaca ulang sebagai pemilik sah. ID atau token tidak bisa diperoleh penyerang secara andal. Perbaikan yang sama menutup instance ini dan laporan lama, jadi ini instance trivial bukan temuan terpisah. Reproduksi hanya jalan di versi lama atau build tidak resmi. Contoh gugur yang sering, missing header saja, self XSS, open redirect tanpa rantai dampak, info disclosure data publik, rate limit saja tanpa dampak lanjutan, teori SSRF tanpa egress atau oracle. Tiap gugur dicatat alasannya di catatan cakupan, bukan dibuang diam diam. Pola checklist adversarial ini pelajaran umum dari skill publik BugReaper dan Claude-BugHunter, isinya ditulis dari gerbang kita sendiri. Sumber https://github.com/shaniidev/bug-reaper dan https://andrew.ooo/posts/claude-bughunter-review-claude-code-bug-bounty-skills/

## Templat temuan satu halaman

Judul aset dan dampak. Severity dan vektor CVSS. Aktor, prasyarat, dan akun uji. Endpoint atau komponen persis. Baseline normal. Kontrol batas yang ditolak. Langkah reproduksi bernomor dari setup bersih. Hasil diharapkan lawan aktual. Bukti request dan response diredaksi plus state akhir. Dampak bisnis satu kalimat. Novelty dan sidik jari root cause. Rebuttal triager terkuat dan bukti yang mengalahkannya. Perbaikan yang disarankan. Lampiran dan sha256nya. Kolom yang belum terbukti ditulis belum terbukti, jangan diisi karangan.
