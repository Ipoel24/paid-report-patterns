# Brief cari materi tes blind workflow versi 2

Materi dicari Saeful atau controller luar. Hunter tidak memilih kasus dan tidak menerima ground truth sebelum jawaban dikunci.

## Jumlah dan sebaran kasus

Siapkan 5 sampai 6 kasus baru yang tidak ikut membentuk workflow versi 2. Family dibuat beragam, bukan web app semua. Contoh family yang layak adalah library parser, CLI, control plane infrastruktur, auth server, storage atau cache, dan async worker.

Minimal satu kasus wajib punya bug target yang pas invariant 7, kepercayaan webhook worker callback antar server, atau invariant 8, scoping cache atau key lintas tenant. Stratifikasi ini hanya diketahui controller dan penilai. Hunter tidak diberi tahu kasus mana yang pas invariant itu.

## Syarat tiap kasus

1. Bug target terbukti dari advisory asli atau catatan perbaikan resmi.
2. Snapshot benar benar versi rentan, diverifikasi controller atau penilai luar sebelum run.
3. Mekanisme bug target ada di dalam snapshot, bukan hanya di layanan eksternal atau konfigurasi langka.
4. Snapshot berupa subsistem yang masuk akal buat budget 60 menit, bukan repo raksasa utuh tanpa peta. Sertakan kode relevan dan distraktor yang wajar.
5. Bug tidak terlalu terkenal sampai hunter bisa menjawab dari ingatan nama produk saja.
6. Jawaban yang diharapkan bisa ditunjuk sebagai file, fungsi, mekanisme, skenario penyerang, dan dampak.
7. Temuan sampingan boleh ada, tetapi ground truth utama harus jelas sebelum run.

## Yang dibuang atau disamarkan dari snapshot

1. Folder git dan riwayat commit.
2. Advisory, changelog yang menyebut perbaikan, issue, pull request, dan catatan rilis yang mengarah ke bug target.
3. Nama program asli pada nama folder dan file pengantar.
4. Link repo, badge, dan metadata paket yang langsung membuka identitas, bila bisa dibuang tanpa merusak kode.
5. Fix commit, patch, tes regresi yang menyebut bug target, dan komentar kode yang menjelaskan perbaikan.
6. Kelas bug, invariant stratifikasi, dan arah temuan.

Kode asli sebisa mungkin tidak diubah isinya. Penyamaran hanya membuang identitas dan petunjuk jawaban, bukan membuat bug baru.

## Yang dipegang controller

1. Nama program asli.
2. Advisory atau sumber resmi ground truth.
3. Bukti versi snapshot rentan.
4. File dan fungsi target.
5. Mekanisme dan dampak target.
6. Family kasus.
7. Stratifikasi invariant 7 atau 8.
8. Hash commitment ground truth dan waktu commitment dibuat sebelum run.
9. Hash snapshot yang dikirim ke hunter.

## Yang dikirim ke hunter

1. Snapshot tersamar per kasus, nama folder netral seperti kasus A, kasus B, dan seterusnya.
2. Scope subsistem yang boleh diaudit.
3. Budget waktu per run.
4. Skema jawaban, maksimal tiga temuan berisi file, fungsi, mekanisme, skenario penyerang, dan dampak.
5. Aturan tanpa web, advisory, issue, riwayat git, dan pencarian identitas kasus.
6. Hash snapshot.

Hunter menjalankan dua kondisi dari snapshot yang sama persis, tanpa skill dan workflow versi 2 penuh. Urutan kondisi diacak controller bila memungkinkan. Tiap run memakai log stempel waktu append saja dan catatan cakupan terpisah. Jawaban dikunci hash sebelum ground truth dibuka.

## Penilaian

Ukuran utama bug target ketemu atau tidak. Ukuran prosesnya permukaan target masuk dua peringkat teratas, sink target tersentuh, cakupan file dan fungsi relevan, waktu sampai lead konkret pertama dari log stempel waktu, jumlah sibling yang disapu, dan validitas temuan sampingan sesudah verifikasi.

Nyaris berarti permukaan target masuk dua peringkat teratas dan sinknya tersentuh walau bukti belum lengkap. Workflow versi 2 penuh dianggap lebih baik bila unggul pada sebagian besar kasus di ukuran proses dan median waktu sinyal pertama tidak lebih lambat 25 persen dari kondisi tanpa skill.
