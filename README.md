# GradeCLI

Kalkulator IPK dan target nilai sederhana berbasis terminal menggunakan skala penilaian standar ITS (`A`, `AB`, `B`, `BC`, `C`, `D`, `E`).

## Anggota
- Raihan Naufal Ramadhan (NRP: 5025251193)
- Syabil Zihni (NRP: 5025251217)

## Cara Menjalankan
Membutuhkan Python 3.10 atau lebih baru (hanya menggunakan pustaka standar Python).

```bash
python src/grade_cli.py
```

### Menjalankan Pengujian Otomatis
```bash
python -m unittest discover -s tests -v
```

## Perintah yang Tersedia
- `add <nama_matkul> <sks> <nilai>` — Tambah mata kuliah
- `list` — Lihat seluruh mata kuliah, total SKS, dan IPK saat ini
- `update <nomor> <nilai>` — Ubah nilai mata kuliah yang tersimpan
- `target <target_ipk> <sisa_sks>` — Hitung rata-rata nilai yang dibutuhkan untuk mencapai target IPK
- `delete <nomor|all>` — Hapus mata kuliah berdasarkan nomor urutnya, atau gunakan `all` untuk menghapus semua mata kuliah
- `help` — Tampilkan daftar perintah dan skala nilai
- `exit` — Simpan data dan tutup program

## Contoh Penggunaan
```text
$ python src/grade_cli.py
GradeCLI - Kalkulator IPK & Target Nilai
Ketik 'help' untuk melihat daftar perintah, atau 'exit' untuk keluar.
> add KPPL 3 B
Mata kuliah 1 ditambahkan: KPPL (3 SKS, B)
> add Struktur Data 4 A
Mata kuliah 2 ditambahkan: Struktur Data (4 SKS, A)
> list
No   Mata Kuliah    SKS  Nilai   Bobot
--------------------------------------
1    KPPL             3  B         3.0
2    Struktur Data    4  A         4.0
--------------------------------------
Total SKS   : 7
IPK Saat Ini: 3.57 / 4.00
> target 3.80 3
Untuk mencapai IPK 3.80 pada 3 sisa SKS (total 10 SKS), Anda membutuhkan rata-rata nilai 3.83 (minimal A = 4.0).
> update abc A
Masukkan nomor mata kuliah yang valid
> exit
Sampai jumpa!
```
