import tempfile
import unittest
from pathlib import Path

from tools.mcraft import REQUIRED, search_entries, validate_entries


def entry(**changes):
    row = {key: "" for key in REQUIRED}
    row.update({
        "id": "PY-FILES-001",
        "name": "Recursive file finder",
        "language": "Python",
        "category": "files",
        "tags": "directory; recursive; search",
        "purpose": "Find files below a folder",
        "when_to_use": "Search nested directories",
        "when_not_to_use": "Do not use for indexed full-text search",
        "path": "library/python/files/find_files.py",
        "status": "untested",
    })
    row.update(changes)
    return row


class SearchTests(unittest.TestCase):
    def test_query_matches_description_and_ranks(self):
        rows = [entry(), entry(id="JS-HTTP-001", name="HTTP retry", language="JavaScript",
                               purpose="Retry network requests", tags="http; retry")]
        results = search_entries(rows, "nested directory files")
        self.assertEqual(results[0][1]["id"], "PY-FILES-001")

    def test_language_and_tag_filters(self):
        rows = [entry(), entry(id="JS-HTTP-001", language="JavaScript", tags="http; retry")]
        results = search_entries(rows, language="javascript", tag="retry")
        self.assertEqual([row["id"] for _, row in results], ["JS-HTTP-001"])

    def test_no_query_returns_filtered_catalogue(self):
        self.assertEqual(len(search_entries([entry()])), 1)

    def test_duplicate_ids_are_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "library/python/files").mkdir(parents=True)
            (root / "library/python/files/find_files.py").write_text("# placeholder", encoding="utf-8")
            problems = validate_entries([entry(), entry()], root)
            self.assertTrue(any("duplicate id" in problem for problem in problems))

    def test_missing_path_and_bad_status_are_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            problems = validate_entries([entry(path="missing.py", status="unknown")], Path(folder))
            self.assertTrue(any("path does not exist" in problem for problem in problems))
            self.assertTrue(any("invalid status" in problem for problem in problems))


if __name__ == "__main__":
    unittest.main()
