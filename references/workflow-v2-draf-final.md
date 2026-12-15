# Workflow versi 2 draf final untuk dites

Workflow versi 2, penyempurnaan workflow awal.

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

Sesudah satu permukaan disapu, cek kartu pola yang relevan secara singkat untuk variant hunt dan bentuk bukti. Kartu tidak menjadi pintu masuk dan tidak menentukan permukaan pertama. Manfaat cek kartu di titik ini masih hipotesis, karena label langkah pada jawaban lama tidak membuktikan kartu mengarahkan pencarian sejak awal.

## Tahap presisi

Lead terbaik masuk hipotesis dampak, cek novelty, tangga pembuktian, rebuttal triager, dan kalimat bayar. Gerbang ini tidak dipakai membunuh eksplorasi pada tahap recall. Kandidat yang rebuttalnya hanya bisa dijawab asumsi dibuang. Kandidat yang dampaknya baru mekanisme belum layak draf.

## Aturan pindah dan berhenti

Bila permukaan tidak menunjukkan sink atau batas yang bisa ditembus dalam alokasinya, hunter pindah ke peringkat berikutnya dan mencatat alasan pindah. Bagian penutup wajib menyapu sibling dari mekanisme terkuat, memverifikasi lead terkuat, dan mengunci catatan cakupan.
