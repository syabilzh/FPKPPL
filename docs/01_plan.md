# Rencana Proyek: GradeCLI

## Masalah dan Pengguna
Mahasiswa sering kali ingin memeriksa IPK saat ini dan mensimulasikan nilai apa yang dibutuhkan pada sisa SKS untuk mencapai target IPK tertentu. Melakukan perhitungan ini secara manual menggunakan spreadsheet atau kalkulator daring terasa lambat saat ingin mencoba skenario simulasi secara cepat.
**Target pengguna:** Mahasiswa (khususnya mahasiswa ITS yang menggunakan skala nilai A/AB/B/BC/C/D/E) yang terbiasa menggunakan terminal di laptop mereka.

## Metode SDLC
**Waterfall.**
Kami memilih metode Waterfall karena aplikasi ini berukuran kecil (6 kebutuhan yang jelas), aturan penilaian serta perintah CLI sudah terdefinisi dengan baik sejak awal, dan alur yang berurutan (`Rencana -> Kebutuhan -> Use Case -> Desain -> Kode -> Pengujian`) menjaga setiap dokumen tetap selaras dengan ID kebutuhan.

## Anggota dan Pembagian Tugas
| Anggota | Tugas |
|---------|-------|
| Raihan Naufal Ramadhan (5025251193) | Rencana, Kebutuhan (`R1`–`R6`), Desain (Perintah CLI), Kode (`add`, `list`, `target`), Pengujian (fitur milik Syabil) |
| Syabil Zihni (5025251217) | Diagram & Deskripsi Use Case, Desain (Penyimpanan Data & Fungsi), Kode (`update`, `delete`, persistensi JSON), Pengujian (fitur milik Raihan), Slide Presentasi |

## Jadwal Pengerjaan
| Hari | Tahap | Luaran |
|------|-------|--------|
| 1–2 | Rencana (Plan) | `docs/01_plan.md` dan penyiapan repositori |
| 3–4 | Kebutuhan & Use Case | `docs/02_requirements.md`, `docs/03_use_case/use_cases.md`, `docs/03_use_case/use_case_diagram.png` |
| 5–6 | Desain (Design) | `docs/04_design.md` |
| 7–11 | Pengkodean (Code) | `src/grade_cli.py`, `README.md` |
| 12–13 | Pengujian & Perbaikan | `docs/05_testing.md`, `tests/test_grade_cli.py`, perbaikan bug |
| 14 | Pengumpulan & Slide | `docs/slides.pdf`, peninjauan daftar periksa akhir |
