"""GradeCLI: Kalkulator IPK & Target Nilai Berbasis Terminal."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

GRADE_POINTS: dict[str, float] = {
    "A": 4.0,
    "AB": 3.5,
    "B": 3.0,
    "BC": 2.5,
    "C": 2.0,
    "D": 1.0,
    "E": 0.0,
}

VALID_GRADES_TEXT = ", ".join(GRADE_POINTS.keys())
DEFAULT_DATA_FILE = Path("grades.json")
MIN_SKS = 1
MAX_SKS = 24


def load_courses(data_file: Path = DEFAULT_DATA_FILE) -> list[dict]:
    """Muat daftar mata kuliah dari file JSON; kembalikan daftar kosong jika tidak ada atau tidak valid."""
    if not data_file.exists():
        return []
    try:
        raw = json.loads(data_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print(f"Peringatan: '{data_file}' tidak dapat dibaca. Memulai dengan daftar kosong.")
        return []

    if not isinstance(raw, list):
        print(f"Peringatan: Format '{data_file}' tidak valid. Memulai dengan daftar kosong.")
        return []

    valid_courses: list[dict] = []
    for item in raw:
        if (
            isinstance(item, dict)
            and isinstance(item.get("name"), str)
            and item["name"].strip()
            and isinstance(item.get("sks"), int)
            and not isinstance(item["sks"], bool)
            and MIN_SKS <= item["sks"] <= MAX_SKS
            and isinstance(item.get("grade"), str)
            and item["grade"].upper() in GRADE_POINTS
        ):
            valid_courses.append(
                {
                    "name": item["name"].strip(),
                    "sks": item["sks"],
                    "grade": item["grade"].upper(),
                }
            )
    return valid_courses


def save_courses(courses: list[dict], data_file: Path = DEFAULT_DATA_FILE) -> None:
    """Simpan daftar mata kuliah ke file JSON."""
    data_file.write_text(json.dumps(courses, indent=2), encoding="utf-8")


def calculate_gpa(courses: list[dict]) -> tuple[int, float, float]:
    """Kembalikan (total_sks, total_bobot, ipk_tertimbang)."""
    total_sks = sum(course["sks"] for course in courses)
    total_points = sum(course["sks"] * GRADE_POINTS[course["grade"]] for course in courses)
    gpa = total_points / total_sks if total_sks > 0 else 0.0
    return total_sks, total_points, gpa


def _parse_course_index(num_str: str, total_courses: int) -> tuple[int | None, str | None]:
    """Validasi string nomor mata kuliah berbasis-1 dan kembalikan (indeks berbasis-0, pesan error)."""
    if not num_str.isdigit():
        return None, "Masukkan nomor mata kuliah yang valid"
    num = int(num_str)
    if not (1 <= num <= total_courses):
        return None, "Mata kuliah tidak ditemukan"
    return num - 1, None


def _minimum_benchmark_grade(required_avg: float) -> str:
    """Kembalikan nilai huruf terendah yang bobotnya memenuhi atau melebihi required_avg."""
    for grade, points in reversed(list(GRADE_POINTS.items())):
        if points >= required_avg - 1e-9:
            return grade
    return "A"


def add_course(courses: list[dict], args_str: str, data_file: Path = DEFAULT_DATA_FILE) -> str:
    """Validasi input, tambahkan mata kuliah baru, simpan ke disk, dan kembalikan pesan status."""
    parts = args_str.strip().split()
    if len(parts) < 3:
        return "Penggunaan: add <nama_matkul> <sks> <nilai>"

    grade = parts[-1].upper()
    sks_str = parts[-2]
    name = " ".join(parts[:-2]).strip()

    if not name or name in ('""', "''"):
        return "Nama mata kuliah tidak boleh kosong"

    if any(course["name"].lower() == name.lower() for course in courses):
        return f"Mata kuliah '{name}' sudah ada. Gunakan 'update' untuk mengubah nilainya."

    if not sks_str.isdigit() or not (MIN_SKS <= int(sks_str) <= MAX_SKS):
        return f"SKS harus berupa bilangan bulat antara {MIN_SKS} dan {MAX_SKS}"

    if grade not in GRADE_POINTS:
        return f"Nilai tidak valid. Nilai yang berlaku: {VALID_GRADES_TEXT}"

    sks = int(sks_str)
    courses.append({"name": name, "sks": sks, "grade": grade})
    save_courses(courses, data_file)
    return f"Mata kuliah {len(courses)} ditambahkan: {name} ({sks} SKS, {grade})"


def list_courses(courses: list[dict]) -> str:
    """Format seluruh mata kuliah tercatat, total SKS, dan IPK saat ini."""
    if not courses:
        return "Belum ada mata kuliah yang tercatat."

    name_width = max(len("Mata Kuliah"), *(len(c["name"]) for c in courses))
    lines = [
        f"{'No':<4} {'Mata Kuliah':<{name_width}}  {'SKS':>3}  {'Nilai':<5}  {'Bobot':>6}",
        "-" * (name_width + 25),
    ]
    for idx, course in enumerate(courses, start=1):
        pts = GRADE_POINTS[course["grade"]]
        lines.append(
            f"{idx:<4} {course['name']:<{name_width}}  {course['sks']:>3}  {course['grade']:<5}  {pts:>6.1f}"
        )

    total_sks, _, gpa = calculate_gpa(courses)
    lines.append("-" * (name_width + 25))
    lines.append(f"Total SKS   : {total_sks}")
    lines.append(f"IPK Saat Ini: {gpa:.2f} / 4.00")
    return "\n".join(lines)


def update_course(courses: list[dict], args_str: str, data_file: Path = DEFAULT_DATA_FILE) -> str:
    """Perbarui nilai huruf mata kuliah berdasarkan nomor urutnya."""
    parts = args_str.strip().split()
    if len(parts) != 2:
        return "Penggunaan: update <nomor> <nilai>"

    idx, err = _parse_course_index(parts[0], len(courses))
    if err is not None or idx is None:
        return err or "Mata kuliah tidak ditemukan"

    grade = parts[1].upper()
    if grade not in GRADE_POINTS:
        return f"Nilai tidak valid. Nilai yang berlaku: {VALID_GRADES_TEXT}"

    courses[idx]["grade"] = grade
    save_courses(courses, data_file)
    return f"Mata kuliah {idx + 1} ({courses[idx]['name']}) diperbarui menjadi {grade}"


def calculate_target(courses: list[dict], args_str: str) -> str:
    """Hitung rata-rata nilai minimal yang dibutuhkan pada sisa SKS untuk mencapai target IPK."""
    parts = args_str.strip().split()
    if len(parts) != 2:
        return "Penggunaan: target <target_ipk> <sisa_sks>"

    target_str = parts[0].replace(",", ".")
    rem_str = parts[1]

    try:
        target_gpa = float(target_str)
    except ValueError:
        return "Target IPK harus berupa angka antara 0.00 dan 4.00"

    if not math.isfinite(target_gpa) or not (0.0 <= target_gpa <= 4.0):
        return "Target IPK harus berupa angka antara 0.00 dan 4.00"

    if not rem_str.isdigit() or int(rem_str) <= 0:
        return "Sisa SKS harus berupa bilangan bulat positif"

    rem_sks = int(rem_str)
    current_sks, current_points, _ = calculate_gpa(courses)
    total_sks = current_sks + rem_sks
    required_avg = (target_gpa * total_sks - current_points) / rem_sks

    if required_avg <= 0.0:
        return f"Target {target_gpa:.2f} sudah tercapai (rata-rata yang dibutuhkan: 0.00)."
    if required_avg > 4.0:
        return f"Target {target_gpa:.2f} tidak dapat dicapai (membutuhkan {required_avg:.2f} > 4.00)."

    benchmark = _minimum_benchmark_grade(required_avg)
    return (
        f"Untuk mencapai IPK {target_gpa:.2f} pada {rem_sks} sisa SKS "
        f"(total {total_sks} SKS), Anda membutuhkan rata-rata nilai {required_avg:.2f} "
        f"(minimal {benchmark} = {GRADE_POINTS[benchmark]:.1f})."
    )


def delete_course(courses: list[dict], args_str: str, data_file: Path = DEFAULT_DATA_FILE) -> str:
    """Hapus mata kuliah berdasarkan nomor urutnya, atau hapus semua dengan 'all', lalu simpan ke disk."""
    parts = args_str.strip().split()
    if len(parts) != 1:
        return "Penggunaan: delete <nomor|all>"

    if parts[0].lower() == "all":
        if not courses:
            return "Belum ada mata kuliah yang tercatat."
        count = len(courses)
        courses.clear()
        save_courses(courses, data_file)
        return f"Semua mata kuliah ({count}) telah dihapus."

    idx, err = _parse_course_index(parts[0], len(courses))
    if err is not None or idx is None:
        return err or "Mata kuliah tidak ditemukan"

    removed = courses.pop(idx)
    save_courses(courses, data_file)
    return f"Mata kuliah {idx + 1} dihapus: {removed['name']}"


def format_help() -> str:
    """Kembalikan daftar perintah yang tersedia dan skala nilai yang berlaku."""
    return (
        "Perintah yang tersedia:\n"
        "  add <nama_matkul> <sks> <nilai>   Tambah mata kuliah (cth: add KPPL 3 A)\n"
        "  list                              Tampilkan semua mata kuliah dan IPK saat ini\n"
        "  update <nomor> <nilai>            Ubah nilai mata kuliah\n"
        "  target <target_ipk> <sisa_sks>    Hitung rata-rata nilai untuk target IPK\n"
        "  delete <nomor|all>                Hapus satu mata kuliah atau semua mata kuliah\n"
        "  help                              Tampilkan pesan bantuan ini\n"
        "  exit                              Simpan dan keluar\n"
        f"Nilai yang berlaku: {VALID_GRADES_TEXT} (A=4.0, AB=3.5, B=3.0, BC=2.5, C=2.0, D=1.0, E=0.0)"
    )


def handle_command(
    line: str,
    courses: list[dict],
    data_file: Path = DEFAULT_DATA_FILE,
) -> tuple[str, bool]:
    """Proses satu baris perintah dan kembalikan (teks_output, harus_keluar)."""
    stripped = line.strip()
    if not stripped:
        return "", False

    parts = stripped.split(maxsplit=1)
    cmd = parts[0].lower()
    args_str = parts[1] if len(parts) > 1 else ""

    if cmd == "add":
        return add_course(courses, args_str, data_file), False
    if cmd == "list":
        return list_courses(courses), False
    if cmd == "update":
        return update_course(courses, args_str, data_file), False
    if cmd == "target":
        return calculate_target(courses, args_str), False
    if cmd == "delete":
        return delete_course(courses, args_str, data_file), False
    if cmd == "help":
        return format_help(), False
    if cmd == "exit":
        save_courses(courses, data_file)
        return "Sampai jumpa!", True

    return f"Perintah '{cmd}' tidak dikenal. Ketik 'help' untuk melihat daftar perintah.", False


def _resolve_data_file(argv: list[str]) -> Path:
    """Tentukan file data opsional dari argumen --data <path>, default ke grades.json."""
    if len(argv) >= 3 and argv[1] == "--data":
        return Path(argv[2])
    return DEFAULT_DATA_FILE


def main() -> None:
    """Jalankan sesi terminal interaktif GradeCLI."""
    data_file = _resolve_data_file(sys.argv)
    courses = load_courses(data_file)

    print("GradeCLI - Kalkulator IPK & Target Nilai")
    print("Ketik 'help' untuk melihat daftar perintah, atau 'exit' untuk keluar.")

    while True:
        try:
            line = input("> ")
        except (EOFError, KeyboardInterrupt):
            save_courses(courses, data_file)
            print("\nSampai jumpa!")
            break

        output, should_exit = handle_command(line, courses, data_file)
        if output:
            print(output)
        if should_exit:
            break


if __name__ == "__main__":
    main()
