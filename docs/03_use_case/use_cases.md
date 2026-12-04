# Use Case: GradeCLI

![Diagram use case](use_case_diagram.png)

## UC1: Tambah Mata Kuliah
- **Aktor:** Pengguna
- **Kebutuhan:** R1, R6
- **Langkah utama:**
  1. Pengguna mengetik `add <nama_matkul> <sks> <nilai>`
  2. Aplikasi memvalidasi nama mata kuliah, SKS (`1`–`24`), dan nilai huruf (`A`, `AB`, `B`, `BC`, `C`, `D`, `E`)
  3. Aplikasi menambahkan mata kuliah dan menyimpannya ke `grades.json`
  4. Aplikasi menampilkan `"Mata kuliah <n> ditambahkan: <nama_matkul> (<sks> SKS, <nilai>)"`
- **Input salah:**
  - Argumen kurang: aplikasi menampilkan `"Penggunaan: add <nama_matkul> <sks> <nilai>"`
  - Nama mata kuliah kosong: aplikasi menampilkan `"Nama mata kuliah tidak boleh kosong"`
  - Nama mata kuliah duplikat: aplikasi menampilkan `"Mata kuliah '<nama_matkul>' sudah ada. Gunakan 'update' untuk mengubah nilainya."`
  - SKS bukan bilangan bulat atau di luar `1`–`24`: aplikasi menampilkan `"SKS harus berupa bilangan bulat antara 1 dan 24"`
  - Nilai huruf tidak valid: aplikasi menampilkan `"Nilai tidak valid. Nilai yang berlaku: A, AB, B, BC, C, D, E"`

## UC2: Lihat Daftar Mata Kuliah & IPK
- **Aktor:** Pengguna
- **Kebutuhan:** R2, R6
- **Langkah utama:**
  1. Pengguna mengetik `list`
  2. Aplikasi menampilkan seluruh mata kuliah tersimpan beserta nomor, nama, SKS, nilai huruf, dan bobot nilai
  3. Aplikasi menampilkan total SKS dan hasil perhitungan IPK yang dibulatkan hingga 2 angka desimal
- **Input salah / Kasus batas:**
  - Belum ada mata kuliah yang tercatat: aplikasi menampilkan `"Belum ada mata kuliah yang tercatat."`

## UC3: Ubah Nilai Mata Kuliah
- **Aktor:** Pengguna
- **Kebutuhan:** R3, R6
- **Langkah utama:**
  1. Pengguna mengetik `update <nomor> <nilai>`
  2. Aplikasi memvalidasi nomor mata kuliah dan nilai huruf yang baru
  3. Aplikasi memperbarui nilai dan menyimpannya ke `grades.json`
  4. Aplikasi menampilkan `"Mata kuliah <n> (<nama_matkul>) diperbarui menjadi <nilai>"`
- **Input salah:**
  - Argumen kurang atau berlebih: aplikasi menampilkan `"Penggunaan: update <nomor> <nilai>"`
  - Nomor bukan bilangan bulat positif: aplikasi menampilkan `"Masukkan nomor mata kuliah yang valid"`
  - Nomor tidak ditemukan di daftar: aplikasi menampilkan `"Mata kuliah tidak ditemukan"`
  - Nilai huruf tidak valid: aplikasi menampilkan `"Nilai tidak valid. Nilai yang berlaku: A, AB, B, BC, C, D, E"`

## UC4: Hitung Target IPK
- **Aktor:** Pengguna
- **Kebutuhan:** R4
- **Langkah utama:**
  1. Pengguna mengetik `target <target_ipk> <sisa_sks>`
  2. Aplikasi memvalidasi `target_ipk` (`0.00`–`4.00`) dan `sisa_sks` (bilangan bulat positif)
  3. Aplikasi menghitung rata-rata bobot nilai yang dibutuhkan pada sisa SKS
  4. Aplikasi menampilkan rata-rata bobot nilai yang dibutuhkan beserta acuan nilai huruf minimal terdekat
- **Input salah / Kasus batas:**
  - Argumen kurang atau berlebih: aplikasi menampilkan `"Penggunaan: target <target_ipk> <sisa_sks>"`
  - `target_ipk` bukan angka atau di luar `0.00`–`4.00`: aplikasi menampilkan `"Target IPK harus berupa angka antara 0.00 dan 4.00"`
  - `sisa_sks` bukan bilangan bulat positif (`>= 1`): aplikasi menampilkan `"Sisa SKS harus berupa bilangan bulat positif"`
  - Rata-rata yang dibutuhkan melebihi `4.00`: aplikasi menampilkan `"Target <target_ipk> tidak dapat dicapai (membutuhkan <rata_rata> > 4.00)."`
  - Rata-rata yang dibutuhkan `<= 0.00`: aplikasi menampilkan `"Target <target_ipk> sudah tercapai (rata-rata yang dibutuhkan: 0.00)."`

## UC5: Hapus Mata Kuliah
- **Aktor:** Pengguna
- **Kebutuhan:** R5, R6
- **Langkah utama:**
  1. Pengguna mengetik `delete <nomor>`
  2. Aplikasi memvalidasi nomor mata kuliah
  3. Aplikasi menghapus mata kuliah, menyimpan ke `grades.json`, dan menampilkan `"Mata kuliah <n> dihapus: <nama_matkul>"`
- **Input salah:**
  - Argumen kurang atau berlebih: aplikasi menampilkan `"Penggunaan: delete <nomor>"`
  - Nomor bukan bilangan bulat positif: aplikasi menampilkan `"Masukkan nomor mata kuliah yang valid"`
  - Nomor tidak ditemukan di daftar: aplikasi menampilkan `"Mata kuliah tidak ditemukan"`
