# Workflow versi 2 draf final untuk dites

Status draf ini belum dipasang dan belum terbukti. Skill tetap di folder draf. Workflow ini disusun dari hasil tes blind tiga kasus, jadi tiga kasus itu tidak boleh dipakai lagi sebagai bukti keberhasilan versi 2.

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

Permukaan diberi peringkat dari jangkauan penyerang, selisih privilege, perubahan terbaru, dan kompleksitas logika. Peringkat ini dikunci sebelum pendalaman supaya sesudah ground truth dibuka bisa dinilai apakah permukaan target masuk dua peringkat teratas.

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

## Protokol tes berikutnya

Tes memakai 5 sampai 6 kasus baru yang tidak ikut membentuk versi 2. Family kasus dibuat beragam, bukan web app semua. Contoh family yang layak adalah library parser, CLI, control plane infrastruktur, auth server, storage atau cache, dan async worker. Ground truth dipegang Saeful atau controller luar. Snapshot subsistem disamarkan, distraktor disertakan, scope dan budget dan skema jawaban diberikan tanpa nama program asli, advisory, fix commit, kelas bug, atau arah temuan.

Prioritas tes adalah dua kondisi dulu, tanpa skill melawan workflow versi 2 penuh, supaya beban run tetap masuk akal. Bila versi 2 penuh menang, tes berikutnya memecah kontribusi inventaris dan catatan cakupan saja melawan invariant dan kartu pola. Tanpa pemecahan lanjutan itu, hasil bagus hanya membuktikan paket versi 2 bekerja, belum menunjukkan bagian mana yang bekerja.

Invariant 7 dan 8 lahir dari temuan pada tes blind lama, jadi keduanya berisiko overfitting dan belum teruji. Controller wajib memastikan minimal satu dari 5 sampai 6 kasus baru memang punya bug target yang pas di invariant 7 atau 8. Stratifikasi itu hanya diketahui controller dan penilai, tidak diberitahu ke hunter, supaya invariant itu benar benar dites daya tangkapnya dan bukan hanya menjelaskan masa lalu.

Ukuran utama tetap bug target ketemu atau tidak. Ukuran prosesnya adalah permukaan target masuk dua peringkat teratas, sink target tersentuh, cakupan file dan fungsi relevan, waktu sampai sinyal pertama, jumlah sibling yang disapu, dan validitas temuan sampingan sesudah verifikasi. Nyaris berarti permukaan target masuk dua peringkat teratas dan sinknya tersentuh walau bukti belum lengkap.

Waktu sampai sinyal pertama tidak boleh direkonstruksi di jawaban akhir. Hunter mencatat stempel waktu di file log terpisah pada saat kejadian, bukan sesudah run selesai. Kejadian minimum yang dicatat adalah mulai inventaris, inventaris dikunci, mulai sapuan tiap permukaan, lead konkret pertama muncul, mulai pendalaman, mulai sapuan sibling, dan jawaban dikunci. Lead konkret pertama berarti file, fungsi, dan mekanisme awal sudah bisa ditunjuk, bukan sekadar rasa curiga umum. Log memakai waktu epoch dan waktu lokal, ditulis append saja, dan tidak diedit mundur. Bila log stempel waktu tidak ada, ukuran waktu sinyal pertama dinyatakan tidak terukur.

Versi baru dianggap lebih baik bila unggul pada sebagian besar kasus di ukuran proses dan tidak memperlambat waktu sampai sinyal pertama secara berarti. Ambang berarti harus dikunci sebelum tes, misalnya median waktu sinyal pertama tidak lebih lambat 25 persen dari kondisi pembanding.

## Keputusan temuan sampingan lama

Temuan signing key webhook Zitadel lanjut hanya sebagai draf bersyarat sesudah PoC membuktikan role viewer yang bukan pemilik bisa mengambil signing key. Temuan scope API key billing manager AutoGPT dibuang karena risiko duplikat tinggi. Keduanya bukan bukti skill berhasil.
