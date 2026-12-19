# Design: Pencatatan Lamaran Kerja

## Pilihan teknologi

Python saja, tanpa framework. Datanya disimpan di file JSON lokal supaya
gampang dibaca dan dicadangkan. Untuk skala ratusan baris, database sungguhan
belum perlu.

## Struktur data

Satu lamaran punya field: id, perusahaan, posisi, tanggal_melamar, jalur,
status, catatan, dan diubah_pada. Status dibatasi ke daftar tetap: terkirim,
dibalas, interview, ditolak, diterima. Di luar daftar itu ditolak supaya
datanya rapi.

## Alur

- Tambah lamaran: validasi perusahaan dan posisi tidak kosong, lalu simpan.
- Ubah status: cari berdasarkan id, ganti status, perbarui diubah_pada.
- Daftar dan filter: baca semua, saring sesuai status bila diminta.
- Cari perusahaan: cocokkan nama tanpa peduli huruf besar kecil.

## Yang sengaja tidak dibuat dulu

Login, sinkronisasi cloud, dan pengingat otomatis. Itu bisa menyusul kalau
kebutuhan dasarnya sudah jalan dan benar benar dipakai.
