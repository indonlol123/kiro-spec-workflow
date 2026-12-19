import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cek_spec import cek_spec


class TestCekSpec(unittest.TestCase):
    def buat_spec(self, tmp, lengkap=True):
        folder = Path(tmp)
        (folder / "requirements.md").write_text(
            "# Requirements\n\n## Kriteria penerimaan\n\n- [ ] bisa dipakai\n",
            encoding="utf-8")
        (folder / "design.md").write_text("# Design\n", encoding="utf-8")
        if lengkap:
            (folder / "tasks.md").write_text(
                "# Tasks\n\n- [ ] kerjakan\n", encoding="utf-8")
        return folder

    def test_spec_lengkap_tidak_ada_masalah(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(cek_spec(self.buat_spec(tmp)), [])

    def test_tasks_hilang_terdeteksi(self):
        with tempfile.TemporaryDirectory() as tmp:
            masalah = cek_spec(self.buat_spec(tmp, lengkap=False))
            self.assertTrue(any("tasks.md" in m for m in masalah))

    def test_folder_tidak_ada(self):
        self.assertTrue(cek_spec("folder-yang-tidak-ada-xyz"))

    def test_spec_contoh_di_repo_lengkap(self):
        contoh = Path(__file__).resolve().parent.parent / "specs" / "pencatatan-lamaran"
        self.assertEqual(cek_spec(contoh), [])


if __name__ == "__main__":
    unittest.main()
