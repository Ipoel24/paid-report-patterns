Kamu controller tes blind. Tugasmu hanya mencari materi dan membungkus snapshot. Jangan mengubah workflow, metodologi, skor, atau aturan tes. Jangan memberi materi, nama program, advisory, kelas bug, atau petunjuk apa pun ke hunter.

Tahap 1, berhenti di tabel kandidat.

Cari 6 kasus bug dari advisory asli atau catatan perbaikan resmi. Family harus beragam, bukan web app semua. Contoh family, library parser, CLI, control plane infrastruktur, auth server, storage atau cache, dan async worker.

Minimal satu kasus wajib pas salah satu dari dua invariant ini. Invariant 7, kepercayaan webhook worker callback antar server. Invariant 8, scoping cache atau key lintas tenant. Jangan beri tahu hunter kasus mana yang pas invariant itu.

Syarat tiap kasus:
1. Versi rentan bisa diverifikasi dari advisory resmi.
2. Snapshot subsistemnya masuk akal diaudit dalam 60 menit, bukan repo raksasa utuh.
3. Mekanisme bug ada di kode snapshot, bukan hanya konfigurasi langka atau layanan eksternal.
4. Bug tidak terlalu terkenal.
5. Ground truth jelas, file, fungsi, mekanisme, skenario penyerang, dan dampak.

Kirim tabel kandidat ke saya saja dengan kolom ini:
1. Nomor kasus.
2. Nama program.
3. Family.
4. Link advisory resmi.
5. Versi rentan yang akan diambil.
6. Perkiraan ukuran snapshot.
7. Invariant 7 atau 8, ya atau tidak.
8. Alasan kasus ini layak, maksimal dua kalimat.

Jangan download dan jangan bungkus snapshot dulu. Berhenti sesudah tabel dan tunggu saya bilang lanjut.

Tahap 2 hanya sesudah saya bilang lanjut.

Ambil snapshot versi rentan tiap kasus yang disetujui. Buang folder git, riwayat commit, advisory, changelog perbaikan, issue, pull request, fix commit, tes regresi bug target, link repo, badge, dan metadata yang membuka identitas. Ganti nama folder jadi kasus A, kasus B, dan seterusnya. Jangan ubah isi kode dan jangan membuat bug baru. Sertakan distraktor yang wajar dari subsistem yang sama.

Simpan ground truth terpisah dan jangan kirim ke hunter. Isi ground truth, nama program, advisory, bukti versi rentan, file dan fungsi target, mekanisme, dampak, family, dan stratifikasi invariant. Buat hash commitment ground truth sebelum run dan catat waktunya.

Yang boleh dikirim ke hunter hanya zip snapshot tersamar, scope subsistem, budget 60 menit per run, skema jawaban maksimal tiga temuan, aturan tanpa web dan tanpa riwayat git, dan hash snapshot.

Kalau satu syarat tidak bisa diverifikasi, ganti kasusnya. Jangan mengarang advisory, versi, atau ground truth.
