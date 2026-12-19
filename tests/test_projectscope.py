import tempfile
import unittest
from pathlib import Path

from projectscope import human_size, scan_project


class ProjectScopeTests(unittest.TestCase):
    def test_human_size(self):
        self.assertEqual(human_size(0), "0 B")
        self.assertEqual(human_size(1024), "1.0 KB")

    def test_counts_files_and_types(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "a.py").write_text("print('ok')", encoding="utf-8")
            (root / "notes").write_text("hello", encoding="utf-8")
            (root / "nested").mkdir()
            (root / "nested" / "b.py").write_text("x = 1", encoding="utf-8")
            report = scan_project(root)
            self.assertEqual(report["summary"]["files"], 3)
            self.assertEqual(report["summary"]["directories"], 1)
            kinds = {item["extension"]: item["count"] for item in report["file_types"]}
            self.assertEqual(kinds[".py"], 2)
            self.assertEqual(kinds["[no extension]"], 1)

    def test_ignores_generated_and_hidden_paths_by_default(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "node_modules").mkdir()
            (root / "node_modules" / "ignored.js").write_text("x", encoding="utf-8")
            (root / ".secret").write_text("x", encoding="utf-8")
            (root / "visible.txt").write_text("ok", encoding="utf-8")
            report = scan_project(root)
            self.assertEqual(report["summary"]["files"], 1)

    def test_top_limit_and_read_only_flag(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "small.txt").write_text("x", encoding="utf-8")
            (root / "large.txt").write_text("12345", encoding="utf-8")
            report = scan_project(root, top=1)
            self.assertEqual(report["largest_files"][0]["path"], "large.txt")
            self.assertTrue(report["read_only"])

    def test_rejects_negative_top(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                scan_project(temp, top=-1)


if __name__ == "__main__":
    unittest.main()
