# Proses business logic

Catatan ini hanya mencatat proses yang diceritakan report atau writeupnya. Kolom yang tidak diceritakan ditulis tidak diceritakan. Jalan buntu tidak dikarang.

## Poin loyalitas negatif di platform taruhan privat

Sumber: https://bugbounty.wiki/r/writeups-how-i-made-5-000-overnight-using-cybersecurity-skills-by-dreadpacket

Titik awal: menjelajahi bagian Mall tempat poin loyalitas ditukar hadiah, lalu menangkap request tambah ke keranjang.

Sinyal curiga: body request membawa identitas hadiah sekaligus harga poinnya, padahal harga adalah sifat hadiah dan seharusnya diambil server dari katalog.

Langkah pembuktian: mengubah field harga poin menjadi negatif besar, melihat respons sukses, lalu menaikkan jumlah di keranjang sampai saldo poin menjadi 8,8 juta dan setara kredit FreePlay 2.200 dolar AS. Writeup menyebut dibayar 5.000 dolar AS.

Jalan buntu: tidak diceritakan

## Harga produk diubah di Acronis

Sumber: https://hackerone.com/reports/1403176

Titik awal: membeli produk di toko regional program, mengisi data, lalu mencegat request saat menekan tombol beli.

Sinyal curiga: harga produk ikut terkirim di request yang bisa diubah sebelum diteruskan.

Langkah pembuktian: mengubah harga di request, lalu menunjukkan nominal di gateway pembayaran ikut berubah, termasuk jalur Bitcoin, bukan hanya tampilan.

Jalan buntu: triager awalnya menduga perubahan hanya berdampak ke tampilan dan meminta bukti tambahan. Reporter menjawab dengan bukti gateway, lalu report ditriase dan bounty ditransfer.

## Kursi pecahan di Krisp

Sumber: https://hackerone.com/reports/1446090

Titik awal: membuat tim, membuka billing, dan mendengarkan trafik saat menambah kursi.

Sinyal curiga: jumlah kursi dikirim sebagai angka yang bisa diganti pecahan, sementara harga per kursi tetap.

Langkah pembuktian: mengganti jumlah kursi menjadi 1,9 sehingga kursi bertambah 2 tetapi harga hanya naik sebesar 1 kursi, lalu tim program memverifikasi sampai checkout.

Jalan buntu: reporter tidak bisa menyelesaikan pembayaran karena masa trial dan kartu tidak live, lalu tim program awalnya menduga dampaknya hanya frontend. Keraguan itu selesai sesudah tim program sendiri menjalankan checkout.

## Kupon ditebus berkali kali di Instacart

Sumber: https://hackerone.com/reports/157996

Titik awal: membuka fitur kode promo di akun sendiri.

Sinyal curiga: tidak diceritakan

Langkah pembuktian: mencegat request penukaran kupon dan mengirimnya berkali kali secara asinkron sampai kupon yang sama ditebus berulang dan diskon menumpuk, dengan contoh pesanan berdiskon 31,63 dolar AS dari kupon yang terpasang dua kali.

Jalan buntu: perbaikan pertama menutup penukaran kode yang sama, tetapi reporter menemukan bypass dengan menebus dua kode pengguna baru yang berbeda secara asinkron sehingga keduanya terpasang. Program memperbaikinya lagi dan memberi bounty tambahan.

## Diskon biaya diterima 30 kali di Stripe

Sumber: https://hackerone.com/reports/1849626

Titik awal: reporter adalah pelanggan asli yang menerima tawaran diskon biaya 20.000 dolar AS dan melihat prompt penerimaan di dashboard.

Sinyal curiga: penerimaan tawaran sekali pakai adalah satu request yang bisa diuji race conditionnya.

Langkah pembuktian: memanggil endpoint penerimaan 30 kali sampai 30 diskon terpasang menjadi kapasitas bebas biaya 600.000 dolar AS, lalu menunjukkan daftar diskonnya lewat API.

Jalan buntu: sesudah perbaikan pertama, retest masih berhasil menebus 23 dari 30 percobaan bersamaan. Perbaikan kedua baru menutup race itu. Report dibayar 5.000 dolar AS.

## Gift card ditebus 7 kali di Reverb

Sumber: https://hackerone.com/reports/759247

Titik awal: login, membeli gift card, lalu membuka halaman penukaran di sandbox.

Sinyal curiga: tidak diceritakan

Langkah pembuktian: mencegat request penukaran dan mengirimnya bersamaan dengan Turbo Intruder sampai banyak respons sukses, lalu memeriksa saldo kredit yang naik dari gift card 25 dolar AS menjadi 175 dolar AS.

Jalan buntu: tidak diceritakan

## Kupon draft lama di WooCommerce

Sumber: https://www.baradika.web.id/blog/woocommerce-coupon-bypass-bounty

Titik awal: mengutak atik endpoint Store API dan memperhatikan fitur pesanan draft yang bisa dibayar belakangan.

Sinyal curiga: validasi kupon berjalan di tahap berbeda antara checkout segar dan pembayaran pesanan lama, jadi dua jalur itu mungkin tidak sama ketatnya.

Langkah pembuktian: sebagai tamu membuat tiga pesanan draft dengan kupon berbatas global 1, membiarkan batas habis lewat checkout normal, membuktikan checkout segar ditolak, lalu membayar tiga draft lama sampai hitungan pemakaian menjadi 4 dari batas 1.

Jalan buntu: triase awalnya meminta info tambahan dan menurunkan severity dari High ke Low. Reporter mengirim rekaman layar dan bukti HTTP mentah, lalu report selesai dengan bounty 100 dolar AS.

## Varian barang diganti tanpa harga baru di Solidus

Sumber: https://bugbounty.wiki/r/solidus-incomplete-fix-for-ghsa-r9gh-7v7c-6g4j-guests-still-buy-any-variant-at

Titik awal: membaca perbaikan advisory sebelumnya yang hanya menutup jalur API, lalu memeriksa apakah jalur storefront memakai atribut yang sama.

Sinyal curiga: kode inti masih mengizinkan variant_id bersama id line item lama, template storefront masih menerima atribut bersarang itu, dan line item yang sudah tersimpan tidak pernah dihitung ulang harganya saat varian berubah.

Langkah pembuktian: sebagai tamu menambah barang murah 1 dolar AS, mengirim form update keranjang dengan satu field variant_id tambahan ke barang 500 dolar AS, menyelesaikan checkout, lalu membaca database dan kontrol normal serta kontrol API untuk memisahkan sebabnya.

Jalan buntu: tidak diceritakan

## Ember rate limit diisi ulang di Shopify

Sumber: https://hackerone.com/reports/481518

Titik awal: melihat aplikasi GraphQL dan memahami ember biaya query yang terisi ulang menurut waktu.

Sinyal curiga: parameter jumlah bisa diisi negatif dan menghasilkan biaya negatif.

Langkah pembuktian: menghabiskan ember sampai tersisa sedikit, mengirim query berbiaya negatif untuk mengisi ember kembali ke maksimum, lalu membuktikan query normal jalan lagi.

Jalan buntu: bug diakui, ditriase, dan diperbaiki, tetapi program menyatakan tidak layak bounty karena dampaknya dinilai denial of service. Reporter membantah dengan alasan keuntungan tidak adil, tetapi keputusan bounty tidak berubah di halaman yang terbaca.

## Trial hidup lagi di Doppler

Sumber: https://adityasunny06.medium.com/how-i-identified-a-revenue-loss-bug-in-dopplers-free-trial-system-b88919aa161f

Titik awal: berburu bug di sistem trial platform SaaS dengan browser dan Burp Suite.

Sinyal curiga: tidak diceritakan

Langkah pembuktian: membuat akun, mengaktifkan trial 14 hari, membatalkannya dan pindah ke mode gratis, lalu kembali ke mode berbayar sampai fitur premium kembali tanpa pembayaran.

Jalan buntu: tidak diceritakan
