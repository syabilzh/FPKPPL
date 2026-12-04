"""Pengujian otomatis untuk GradeCLI mencakup R1-R6 dan kasus input yang salah."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_FILE = ROOT / "src" / "grade_cli.py"
sys.path.insert(0, str(ROOT / "src"))

import grade_cli  # noqa: E402


class GradeCLITests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.tmp_dir.name) / "grades.json"
        self.courses: list[dict] = []

    def tearDown(self) -> None:
        self.tmp_dir.cleanup()

    def test_r1_add_course_valid_and_multiword(self) -> None:
        msg = grade_cli.add_course(self.courses, "Struktur Data 4 AB", self.data_file)
        self.assertEqual(msg, "Mata kuliah 1 ditambahkan: Struktur Data (4 SKS, AB)")
        self.assertEqual(len(self.courses), 1)

    def test_r1_add_course_invalid_inputs(self) -> None:
        self.assertEqual(
            grade_cli.add_course(self.courses, "KPPL", self.data_file),
            "Penggunaan: add <nama_matkul> <sks> <nilai>",
        )
        self.assertEqual(
            grade_cli.add_course(self.courses, '"" 3 A', self.data_file),
            "Nama mata kuliah tidak boleh kosong",
        )
        self.assertEqual(
            grade_cli.add_course(self.courses, "KPPL abc A", self.data_file),
            "SKS harus berupa bilangan bulat antara 1 dan 24",
        )
        self.assertEqual(
            grade_cli.add_course(self.courses, "KPPL 0 A", self.data_file),
            "SKS harus berupa bilangan bulat antara 1 dan 24",
        )
        self.assertEqual(
            grade_cli.add_course(self.courses, "KPPL 3 Z", self.data_file),
            "Nilai tidak valid. Nilai yang berlaku: A, AB, B, BC, C, D, E",
        )

    def test_r2_list_courses_empty_and_non_empty(self) -> None:
        self.assertEqual(
            grade_cli.list_courses(self.courses),
            "Belum ada mata kuliah yang tercatat.",
        )
        grade_cli.add_course(self.courses, "KPPL 3 A", self.data_file)
        grade_cli.add_course(self.courses, "Basis Data 3 B", self.data_file)
        out = grade_cli.list_courses(self.courses)
        self.assertIn("Total SKS   : 6", out)
        self.assertIn("IPK Saat Ini: 3.50 / 4.00", out)

    def test_r3_update_course_valid_and_invalid(self) -> None:
        grade_cli.add_course(self.courses, "KPPL 3 B", self.data_file)
        self.assertEqual(
            grade_cli.update_course(self.courses, "1 A", self.data_file),
            "Mata kuliah 1 (KPPL) diperbarui menjadi A",
        )
        self.assertEqual(
            grade_cli.update_course(self.courses, "abc A", self.data_file),
            "Masukkan nomor mata kuliah yang valid",
        )
        self.assertEqual(
            grade_cli.update_course(self.courses, "99 A", self.data_file),
            "Mata kuliah tidak ditemukan",
        )
        self.assertEqual(
            grade_cli.update_course(self.courses, "1 X", self.data_file),
            "Nilai tidak valid. Nilai yang berlaku: A, AB, B, BC, C, D, E",
        )

    def test_r4_calculate_target_reachable_unreachable_secured_invalid(self) -> None:
        grade_cli.add_course(self.courses, "KPPL 4 B", self.data_file)
        # Saat ini: 4 SKS * 3.0 = 12 bobot. Target 3.50 dengan 4 sisa SKS => (3.5*8 - 12)/4 = 4.00
        out = grade_cli.calculate_target(self.courses, "3.50 4")
        self.assertIn("rata-rata nilai 4.00", out)
        self.assertIn("minimal A = 4.0", out)

        # Target tidak dapat dicapai
        out_unreach = grade_cli.calculate_target(self.courses, "3.80 4")
        self.assertIn("tidak dapat dicapai", out_unreach)

        # Target sudah tercapai
        out_secured = grade_cli.calculate_target(self.courses, "1.00 4")
        self.assertIn("sudah tercapai", out_secured)

        # Input target tidak valid
        self.assertEqual(
            grade_cli.calculate_target(self.courses, "4.50 4"),
            "Target IPK harus berupa angka antara 0.00 dan 4.00",
        )
        self.assertEqual(
            grade_cli.calculate_target(self.courses, "3.50 0"),
            "Sisa SKS harus berupa bilangan bulat positif",
        )
        self.assertEqual(
            grade_cli.calculate_target(self.courses, "nan 4"),
            "Target IPK harus berupa angka antara 0.00 dan 4.00",
        )

    def test_r5_delete_course_valid_and_invalid(self) -> None:
        grade_cli.add_course(self.courses, "KPPL 3 A", self.data_file)
        self.assertEqual(
            grade_cli.delete_course(self.courses, "abc", self.data_file),
            "Masukkan nomor mata kuliah yang valid",
        )
        self.assertEqual(
            grade_cli.delete_course(self.courses, "5", self.data_file),
            "Mata kuliah tidak ditemukan",
        )
        self.assertEqual(
            grade_cli.delete_course(self.courses, "1", self.data_file),
            "Mata kuliah 1 dihapus: KPPL",
        )
        self.assertEqual(self.courses, [])

    def test_r5_delete_all_courses(self) -> None:
        self.assertEqual(
            grade_cli.delete_course(self.courses, "all", self.data_file),
            "Belum ada mata kuliah yang tercatat.",
        )
        grade_cli.add_course(self.courses, "KPPL 3 A", self.data_file)
        grade_cli.add_course(self.courses, "Basis Data 3 B", self.data_file)
        self.assertEqual(
            grade_cli.delete_course(self.courses, "ALL", self.data_file),
            "Semua mata kuliah (2) telah dihapus.",
        )
        self.assertEqual(self.courses, [])
        self.assertEqual(grade_cli.load_courses(self.data_file), [])

    def test_r6_persistence_and_corrupted_file_handling(self) -> None:
        grade_cli.add_course(self.courses, "KPPL 3 A", self.data_file)
        reloaded = grade_cli.load_courses(self.data_file)
        self.assertEqual(reloaded, [{"name": "KPPL", "sks": 3, "grade": "A"}])

        # File JSON yang rusak tidak boleh menyebabkan crash
        self.data_file.write_text("{not valid json", encoding="utf-8")
        self.assertEqual(grade_cli.load_courses(self.data_file), [])

    def test_cli_end_to_end_subprocess(self) -> None:
        commands = "\n".join(
            [
                "add KPPL 3 B",
                "add Struktur Data 4 A",
                "list",
                "update 1 AB",
                "target 3.80 3",
                "delete 99",
                "exit",
            ]
        )
        proc = subprocess.run(
            [sys.executable, str(SRC_FILE), "--data", str(self.data_file)],
            input=commands,
            text=True,
            capture_output=True,
            check=True,
        )
        self.assertIn("Mata kuliah 1 ditambahkan: KPPL (3 SKS, B)", proc.stdout)
        self.assertIn("Mata kuliah 2 ditambahkan: Struktur Data (4 SKS, A)", proc.stdout)
        self.assertIn("IPK Saat Ini: 3.57 / 4.00", proc.stdout)
        self.assertIn("Mata kuliah 1 (KPPL) diperbarui menjadi AB", proc.stdout)
        self.assertIn("Mata kuliah tidak ditemukan", proc.stdout)
        self.assertIn("Sampai jumpa!", proc.stdout)


if __name__ == "__main__":
    unittest.main()
