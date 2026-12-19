"""Pemeriksa kelengkapan spec ala alur Kiro.

Memastikan satu folder spec punya requirements.md, design.md, dan tasks.md,
requirements punya kriteria penerimaan, dan tasks punya checklist.
"""

import sys
from pathlib import Path

FILE_WAJIB = ["requirements.md", "design.md", "tasks.md"]


def cek_spec(folder):
    """Kembalikan daftar masalah. Kosong artinya spec lengkap."""
    folder = Path(folder)
    masalah = []
    if not folder.is_dir():
        return [f"folder tidak ditemukan: {folder}"]
    for nama in FILE_WAJIB:
        if not (folder / nama).is_file():
            masalah.append(f"file wajib belum ada: {nama}")
    req = folder / "requirements.md"
    if req.is_file() and "kriteria penerimaan" not in req.read_text(encoding="utf-8").lower():
        masalah.append("requirements.md belum punya bagian kriteria penerimaan")
    tasks = folder / "tasks.md"
    if tasks.is_file():
        isi = tasks.read_text(encoding="utf-8")
        if "- [ ]" not in isi and "- [x]" not in isi:
            masalah.append("tasks.md belum punya checklist tugas")
    return masalah


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print("pakai: python cek_spec.py <folder-spec>")
        return 2
    masalah = cek_spec(argv[0])
    if masalah:
        print("spec belum lengkap:")
        for m in masalah:
            print(f"  - {m}")
        return 1
    print(f"spec di {argv[0]} lengkap: requirements, design, dan tasks ada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
