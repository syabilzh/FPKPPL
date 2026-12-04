# Pengujian: GradeCLI

## Kasus Uji Manual CLI (Pengujian 1)

Dijalankan pada `python src/grade_cli.py` menggunakan file sementara `grades.json` yang bersih.

| ID | Keb | Input | Hasil yang Diharapkan | Hasil Aktual | Status |
|----|-----|-------|-----------------------|--------------|--------|
| T1 | R2 | `list` (kondisi kosong) | `"Belum ada mata kuliah yang tercatat."` | `"Belum ada mata kuliah yang tercatat."` | Lulus |
| T2 | R1 | `add KPPL 3 B` | Mata kuliah 1 ditambahkan (`KPPL`, 3 SKS, B) | `Mata kuliah 1 ditambahkan: KPPL (3 SKS, B)` | Lulus |
| T3 | R1 | `add Struktur Data 4 A` | Mata kuliah 2 ditambahkan (`Struktur Data`, 4 SKS, A) | `Mata kuliah 2 ditambahkan: Struktur Data (4 SKS, A)` | Lulus |
| T4 | R1 | `add` (tanpa argumen) | Pesan panduan penggunaan | `Penggunaan: add <nama_matkul> <sks> <nilai>` | Lulus |
| T5 | R1 | `add Basis Data abc A` | Pesan error validasi SKS | `SKS harus berupa bilangan bulat antara 1 dan 24` | Lulus |
| T6 | R1 | `add Basis Data 3 Z` | Pesan nilai tidak valid | `Nilai tidak valid. Nilai yang berlaku: A, AB, B, BC, C, D, E` | Lulus |
| T7 | R2 | `list` (2 mata kuliah) | Tabel dengan Total SKS = 7, IPK = 3.57 | Tabel tampil dengan `Total SKS   : 7`, `IPK Saat Ini: 3.57 / 4.00` | Lulus |
| T8 | R3 | `update 1 AB` | Mata kuliah 1 diperbarui menjadi AB | `Mata kuliah 1 (KPPL) diperbarui menjadi AB` | Lulus |
| T9 | R3 | `update abc A` | Pesan nomor tidak valid (tanpa crash) | `Masukkan nomor mata kuliah yang valid` | Lulus |
| T10 | R3 | `update 99 A` | Mata kuliah tidak ditemukan | `Mata kuliah tidak ditemukan` | Lulus |
| T11 | R4 | `target 3.80 3` | Rata-rata dibutuhkan = 3.83 (minimal A) | `Untuk mencapai IPK 3.80 pada 3 sisa SKS (total 10 SKS), Anda membutuhkan rata-rata nilai 3.83 (minimal A = 4.0).` | Lulus |
| T12 | R4 | `target 4.50 4` | Pesan error target IPK di luar rentang | `Target IPK harus berupa angka antara 0.00 dan 4.00` | Lulus |
| T13 | R4 | `target 3.95 2` | Target tidak dapat dicapai (> 4.00) | `Target 3.95 tidak dapat dicapai (membutuhkan 4.53 > 4.00).` | Lulus |
| T14 | R5 | `delete 2` lalu `delete 99` | Mata kuliah 2 dihapus; 99 tidak ditemukan | `Mata kuliah 2 dihapus: Struktur Data`; `Mata kuliah tidak ditemukan` | Lulus |
| T15 | R6 | Jalankan ulang aplikasi dan ketik `list` | Data `KPPL (3 SKS, AB)` termuat ulang dengan IPK 3.50 | Tabel menampilkan `1 KPPL 3 AB 3.5`, `Total SKS   : 3`, `IPK Saat Ini: 3.50 / 4.00` | Lulus |

## Rangkaian Pengujian Otomatis

Perintah yang dijalankan:
```bash
python -m unittest discover -s tests -v
```
Hasil: `8/8` pengujian unit otomatis dan end-to-end subprocess lulus (`0.261s`), mencakup `R1`–`R6` serta pemulihan file JSON yang rusak.

## Ringkasan
15 kasus uji manual CLI (`T1`–`T15`) dan 8 pengujian unit/subprocess otomatis telah dijalankan: **semuanya lulus tanpa crash**.
