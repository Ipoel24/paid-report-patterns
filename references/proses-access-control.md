# Proses access control

Catatan ini hanya untuk writeup dan report yang menjelaskan prosesnya. Tiap catatan berisi titik awal, sinyal curiga, langkah pembuktian, dan jalan buntu. Kolom yang tidak diceritakan sumbernya ditulis tidak diceritakan. Ringkasan ditulis dengan kata sendiri dan URL sumber selalu dicantumkan.

Jumlah catatan proses: 12. Jalan buntu terisi: 6. Jalan buntu tidak diceritakan: 6.

## 1. Shopify Checkout Blocks

Sumber: https://bugbounty.wiki/r/shopify-unauthenticated-access-to-checkout-blocks-employee-only-endpoints-expo

Titik awal: rute staff yang mengalihkan pengunjung anonim ke login karyawan.

Sinyal curiga: pengalihan itu terlihat sebagai satu satunya penjaga dan aturan penjaganya berbasis teks awal URL, sementara framework menyajikan handler yang sama lewat URL data dengan awalan berbeda.

Langkah pembuktian: ambil build id publik dari halaman login saat runtime, minta rute langsung sebagai kontrol, minta handler yang sama lewat URL data tanpa cookie, uji build id palsu sebagai kontrol negatif, uji rute admin yang mengecek sesi sendiri sebagai kontrol pembanding, lalu baca total record dari server tanpa mengunduh semuanya.

Jalan buntu: build id lama memberi 404 dan terlihat seperti sudah diperbaiki. Menguji rute admin saja juga memberi kesan batasnya utuh, padahal rute internal bocor.

## 2. Google panel admin internal

Sumber: https://bugbounty.wiki/r/google-bypassing-googles-authentication-to-access-their-internal-admin-panels

Titik awal: daftar alamat IP Google dari recon yang memuat alamat perangkat internal, padahal rentang itu sudah diblokir dari publik setelah report peneliti lain.

Sinyal curiga: alamat internal membuka halaman login saat dicoba dari browser ponsel, lalu submit kosong membuka panel admin.

Langkah pembuktian: buat PoC di ponsel dan kirim report, jawab pertanyaan program soal proxy yang dipakai, temukan bahwa fitur hemat data browser merutekan trafik lewat proxy Google, pasang proxy yang sama di komputer, lalu dokumentasikan panel lain yang bisa dicapai dengan cara yang sama.

Jalan buntu: alamat yang sama tidak membuka apa pun dari laptop dan perbedaan ponsel lawan laptop awalnya tidak bisa dijelaskan. Listrik padam dan baterai habis adalah pemicu pindah ke ponsel, bukan langkah teknis yang direncanakan.

## 3. Lookyloo capture privat

Sumber: https://bugbounty.wiki/r/writeups-an-unauthenticated-admin-route-in-lookyloo-exposed-every-private-captu

Titik awal: membaca kode handler berbagi capture pada rilis terbaru saat itu.

Sinyal curiga: handler yang mengubah capture menjadi privat tidak mengecek sesi, kepemilikan, dan status saat ini, sementara handler tetangganya meminta autentikasi. Nama admin di path adalah satu satunya tanda privilege.

Langkah pembuktian: kirim POST anonim dengan UUID capture ke rute privat, terima seed dari server, lalu baca capture privat dengan seed itu. Uji juga capture yang sudah privat, karena handler tetap menerbitkan seed baru.

Jalan buntu: tidak diceritakan

## 4. NASA GeoServer

Sumber: https://bugbounty.wiki/r/writeups-how-i-pulled-1-14-million-records-from-a-nasa-server-without-any-login

Titik awal: host staging GeoServer yang konsol adminnya menjawab 401.

Sinyal curiga: operasi discovery juga 401 dengan tantangan Basic auth, yang membuktikan auth memang dipasang. Operasi discovery hanya menjelaskan data, operasi pengambil data adalah sibling yang belum tentu ikut terkunci.

Langkah pembuktian: minta satu record layer tanpa kredensial, minta skema semua layer untuk mengukur skala tanpa menarik banyak data, lalu buktikan filter per pengguna bekerja anonim. Ambil hanya sedikit record per layer dan jangan mencoba aksi tulis.

Jalan buntu: API produksi menolak dan host data lain tidak menjalankan GeoServer sama sekali, jadi permukaan yang terbuka hanya ada di host staging. Itu memaksa pembuktian niat dikunci dari bukti tidak langsung seperti 401 di operasi sibling dan data produksi yang terkunci.

## 5. GitHub fork collaboration

Sumber: https://bugbounty.wiki/r/github-messing-with-github-s-fork-collaboration-for-fun-and-profit

Titik awal: pertanyaan siapa yang boleh menyalakan checkbox kolaborasi fork, karena checkbox itu metadata pull request dan metadata bisa diedit maintainer.

Sinyal curiga: pembuatan pull request dari branch orang lain ditolak dengan pesan izin yang benar, tetapi penolakan itu hanya membuktikan jalur pembuatan.

Langkah pembuktian: buat pull request dengan kolaborasi mati, edit lewat REST untuk menyalakannya, uji akses tulis yang didapat, lalu ulangi pertanyaan yang sama lewat GraphQL untuk pull request orang lain. REST menolak perubahan oleh bukan penulis, GraphQL menerimanya.

Jalan buntu: percobaan pertama berhasil menyalakan grant tetapi akses tulis tidak datang dan sebabnya tidak langsung ketemu. Beberapa hari kemudian baru terlihat grant hanya bekerja bila repo korban adalah fork.

## 6. GitHub pull request inputs

Sumber: https://bugbounty.wiki/r/github-stealing-arbitrary-github-actions-secrets

Titik awal: mencoba input tidak wajar pada base branch pull request lewat GraphQL, yaitu commit hash menggantikan nama branch.

Sinyal curiga: pembuatan menolak dengan pesan base harus branch, dan peneliti baru saja menemukan bug lain di mana cek pembuatan lebih ketat daripada cek pengeditan.

Langkah pembuktian: buat pull request dengan base sah, edit base menjadi commit hash dari fork sendiri, lalu hubungkan keadaan itu ke workflow tepercaya yang berjalan dengan secret repo induk. Commit dari fork bisa dirujuk repo induk karena riwayat fork berbagi commit.

Jalan buntu: pull request berbase commit awalnya terlihat tidak masuk akal dan tidak relevan keamanan, karena pemilik repo tinggal menutupnya. Waktu habis untuk mencari kenapa keadaan aneh itu berguna sebelum kaitannya ke workflow tepercaya ketemu.

## 7. GitHub Actions token repo induk

Sumber: https://bugbounty.wiki/r/github-gain-write-permission-of-repositories-with-a-bug-in-github-actions

Titik awal: kasus penyalahgunaan Actions untuk DDoS lewat fork dan pull request.

Sinyal curiga: kalau sumber daya job pull request dibagi dengan repo induk, token job mungkin ikut dibagi, padahal token itu bisa commit dan membuat package.

Langkah pembuktian: siapkan repo korban dengan workflow, fork tanpa izin commit, ganti workflow di fork, buka pull request, lalu periksa apakah branch utama repo induk berubah. Branch terproteksi dicatat sebagai batas yang aman.

Jalan buntu: tidak diceritakan

## 8. Solidus simpan alamat

Sumber: https://bugbounty.wiki/r/solidus-ghsa-rw5f-incomplete-fix-solidus-admin-address-save-lets-user-managers

Titik awal: advisory lama yang menggambar batas role pengelola pengguna dan fixnya di admin lama serta API.

Sinyal curiga: ada jalur ketiga yang menulis record pengguna yang sama, yaitu aksi simpan alamat di admin baru, dan jalur itu tidak disebut fix.

Langkah pembuktian: buktikan staff bukan admin lewat penolakan di halaman toko, baca form alamat dan token CSRF dari halaman staff sendiri, tambahkan field password ke submit alamat, baca kembali dari proses baru, lalu login sebagai admin dengan password baru. Kontrolnya adalah submit yang sama lewat admin lama yang membuang password.

Jalan buntu: dengan permission set bawaan saja aksi simpan menolak 403 dan instalasi default tidak terkena. Celah baru terbuka setelah toko memberi izin simpan alamat ke role nonadmin, yang masuk akal karena UI sudah menampilkan formnya ke staff itu.

## 9. Shopify Theme Access

Sumber: https://bugbounty.wiki/r/shopify-theme-access-passwords-could-read-staff-member-pii-through-the-admin-a

Titik awal: dokumentasi yang menjanjikan password Theme Access hanya membawa scope tulis tema.

Sinyal curiga: janji dokumentasi belum tentu sama dengan scope yang benar benar diterbitkan, dan API menyediakan field untuk menanyakan scope instalasi saat ini.

Langkah pembuktian: buat password Theme Access di toko sendiri, tanyakan daftar scope lewat GraphQL dan temukan scope baca pengguna ikut terbawa, lalu pakai password yang sama untuk query staff dan buktikan nama, email, dan nomor telepon kembali.

Jalan buntu: tidak diceritakan

## 10. WordPress o2

Sumber: https://bugbounty.wiki/r/wordpress-unauthenticated-disclosure-of-trashed-draft-post-content-via-o2-read-a

Titik awal: endpoint polling publik yang menerima queryVars dari pemanggil.

Sinyal curiga: parameter itu terlihat seperti jalan langsung ke mesin query, termasuk pengendali filter, meta query, dan ukuran halaman.

Langkah pembuktian: kirim kontrol yang memilih post trash tanpa menonaktif filter dan dapat hasil kosong, tambahkan penonaktif filter dan dapat isi penuh satu post, lalu saring meta value draft untuk membuktikan post itu belum pernah publik. Bukti dibatasi satu post dan isinya tidak disimpan.

Jalan buntu: tidak diceritakan

## 11. Vercel kolaborator dicabut

Sumber: https://bugbounty.wiki/r/vercel-revoked-deployment-collaborator-regains-access-to-private-comments-aft

Titik awal: deployment milik sendiri dengan dua akun kolaborator dan request sinkronisasi komentar yang ditangkap proxy.

Sinyal curiga: setelah pencabutan token lama ditolak dengan benar, jadi pertanyaannya adalah apakah keadaan itu bertahan setelah aktivitas normal pihak lain.

Langkah pembuktian: perkecil request tangkapan menjadi replay minimal, cabut kolaborator pertama dan putar ulang requestnya sampai ditolak, undang kolaborator kedua dan biarkan ia berinteraksi dengan toolbar, lalu putar ulang request lama yang sama persis dan terima data privat kembali.

Jalan buntu: tidak diceritakan

## 12. HackerOne export zip

Sumber: https://bugbounty.wiki/r/security-internal-attachments-can-be-exported-via-export-as-zip-feature

Titik awal: report publik sebelumnya soal fitur export yang dianggap fixnya belum lengkap.

Sinyal curiga: lampiran yang sudah dicabut dari thread tidak lagi tampil, tetapi export mengambil isi record dari tempat yang mungkin tidak mengikuti pencabutan itu.

Langkah pembuktian: buka report publik yang lampirannya sudah dicabut, export sebagai zip, ekstrak arsipnya, dan temukan gambar yang dicabut masih ada di dalam.

Jalan buntu: tidak diceritakan
