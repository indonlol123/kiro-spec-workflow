# Kiro Spec Workflow

Repo ini kubuat setelah menyelesaikan kelas Kiro di Dicoding, lulus skor 100
tanggal 17 Desember 2026. Daripada materinya cuma jadi catatan, aku coba
terapkan sendiri cara kerja spec-driven yang diajarkan di kelas itu.

Idenya sederhana: sebelum minta AI menulis kode, fiturnya ditulis dulu jadi
tiga dokumen. Requirements untuk kebutuhannya, design untuk rancangannya,
tasks untuk daftar kerjaannya. Di Kiro urutan ini memang jadi alur bawaannya,
dan menurutku itu bagian paling berguna dari kelasnya. AI jadi tidak menebak
nebak, dan kita juga dipaksa mikir dulu sebelum coding.

Contoh fitur yang kupakai di sini pencatatan lamaran kerja, karena itu yang
sedang kupakai sehari hari. Spec lengkapnya ada di folder
`specs/pencatatan-lamaran/`, steering files contohnya di `.kiro/steering/`.

Ada juga skrip kecil buat memeriksa spec sudah lengkap atau belum:

```bash
python cek_spec.py specs/pencatatan-lamaran
```

Skripnya mengecek tiga file wajib ada, requirements punya kriteria penerimaan,
dan tasks punya checklist yang bisa dicentang. Kalau ada yang kurang, dia
bilang bagian mana yang kurang. Tesnya bisa dijalankan dengan:

```bash
python -m pytest tests/
```

atau kalau tidak ada pytest, pakai unittest bawaan:

```bash
python -m unittest discover tests
```
