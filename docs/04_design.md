# Desain Perangkat Lunak: GradeCLI

## Perintah CLI

| Perintah | Fungsi | Contoh |
|----------|--------|--------|
| `add <nama_matkul> <sks> <nilai>` | Menambahkan mata kuliah baru beserta SKS dan nilai huruf | `add KPPL 3 A` |
| `list` | Menampilkan semua mata kuliah, total SKS, dan IPK saat ini | `list` |
| `update <nomor> <nilai>` | Memperbarui nilai dari mata kuliah yang sudah ada | `update 1 AB` |
| `target <target_ipk> <sisa_sks>` | Menghitung rata-rata nilai minimal yang dibutuhkan untuk target IPK | `target 3.75 20` |
| `delete <nomor>` | Menghapus mata kuliah berdasarkan nomor urut di daftar | `delete 1` |
| `help` | Menampilkan daftar perintah yang tersedia dan skala nilai | `help` |
| `exit` | Menyimpan data dan menutup aplikasi | `exit` |

## Skala Nilai (ITS)

| Nilai Huruf | Bobot |
|-------------|-------|
| `A` | `4.0` |
| `AB` | `3.5` |
| `B` | `3.0` |
| `BC` | `2.5` |
| `C` | `2.0` |
| `D` | `1.0` |
| `E` | `0.0` |

## Penyimpanan Data
Daftar mata kuliah disimpan sebagai list objek JSON di dalam file `grades.json`:
```json
[
  {"name": "KPPL", "sks": 3, "grade": "A"},
  {"name": "Struktur Data", "sks": 4, "grade": "AB"}
]
```
Jika `grades.json` belum ada, aplikasi akan memulai dengan daftar kosong `[]`. Jika `grades.json` rusak atau tidak dapat dibaca, aplikasi akan mencetak pesan peringatan dan tetap berjalan aman dengan daftar kosong tanpa mengalami crash.

## Struktur Kode (`src/grade_cli.py`)

| Fungsi | Tugas | Kebutuhan |
|--------|-------|-----------|
| `load_courses()` | Membaca mata kuliah tersimpan dari `grades.json` | R6 |
| `save_courses()` | Menulis daftar mata kuliah ke `grades.json` | R6 |
| `calculate_gpa()` | Menghitung total SKS dan IPK tertimbang | R2, R4 |
| `add_course()` | Memvalidasi input, menambah mata kuliah, dan menyimpan | R1, R6 |
| `list_courses()` | Memformat dan menampilkan tabel mata kuliah serta IPK | R2 |
| `update_course()` | Memvalidasi nomor dan nilai, memperbarui, dan menyimpan | R3, R6 |
| `calculate_target()` | Menghitung rata-rata nilai minimal untuk target IPK | R4 |
| `delete_course()` | Memvalidasi nomor, menghapus mata kuliah, dan menyimpan | R5, R6 |
| `handle_command()` | Mengurai perintah pengguna dan meneruskan ke handler terkait | R1–R5 |
| `main()` | Menjalankan loop terminal interaktif | R1–R6 |
