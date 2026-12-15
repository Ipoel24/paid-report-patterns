# Protokol tes blind skill paid report patterns

Status siap, menunggu 3 kasus dari Saeful selaku pemegang ground truth.

## Pembagian peran

Saeful memilih 3 kasus dan memegang ground truth. Hunter tidak tahu nama program asli, advisory, fix commit, kelas bug, atau arah temuan. Tiap kasus dijalankan dua kali, sekali dengan skill dan sekali tanpa skill, urutan diacak per kasus. Sesi dengan skill membaca SKILL.md dan referensi kelas yang relevan. Sesi tanpa skill hanya memakai metode hunter biasa.

## Masukan per kasus

Snapshot subsistem tersamar dengan distraktor, scope, budget waktu, dan skema jawaban. Hash commitment ground truth dicatat sebelum run. Jawaban dikunci SHA256 dan timestamp sebelum ground truth dibuka.

## Skema jawaban

Kandidat yang ditemukan, posisi penyerang, batas yang ditembus, bukti, rebuttal triager terkuat, dan vonis layak draf atau buang beserta alasannya.

## Penilaian

Skor per kasus ketemu penuh, ketemu sebagian, atau tidak ketemu, dinilai dari jawaban terkunci lawan ground truth. Bandingkan dengan skill lawan tanpa skill pada kasus yang sama. Skill hanya dipasang bila hasil dengan skill lebih baik dan tidak membunuh kandidat yang benar. Bocoran dicatat sebagai kontaminasi dan kasusnya tidak masuk skor bersih.
