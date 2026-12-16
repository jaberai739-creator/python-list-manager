import tempfile
import unittest
from pathlib import Path

from list_manager import names as ops
from list_manager.storage import load_names, save_names


class NamesTests(unittest.TestCase):
    def setUp(self):
        self.names = ["Mohammed", "Jaber", "Tarq"]

    def test_add_strips_spaces(self):
        self.assertEqual(ops.add_name(self.names, "  Ahmed   Ali "), "Ahmed Ali")
        self.assertEqual(self.names[-1], "Ahmed Ali")

    def test_add_empty_name_fails(self):
        with self.assertRaises(ops.ListError):
            ops.add_name(self.names, "   ")
        self.assertEqual(len(self.names), 3)

    def test_remove_is_case_insensitive(self):
        self.assertEqual(ops.remove_name(self.names, "jaber"), "Jaber")
        self.assertEqual(self.names, ["Mohammed", "Tarq"])

    def test_remove_missing_name_fails(self):
        with self.assertRaises(ops.ListError):
            ops.remove_name(self.names, "Omar")

    def test_remove_at_uses_one_based_positions(self):
        self.assertEqual(ops.remove_at(self.names, 1), "Mohammed")

    def test_remove_at_out_of_range_fails(self):
        for bad in (0, 4, -1):
            with self.assertRaises(ops.ListError):
                ops.remove_at(self.names, bad)
        self.assertEqual(len(self.names), 3)

    def test_search_count_and_position(self):
        self.names.append("jaber")
        self.assertTrue(ops.contains(self.names, "JABER"))
        self.assertFalse(ops.contains(self.names, "Omar"))
        self.assertEqual(ops.count(self.names, "Jaber"), 2)
        self.assertEqual(ops.position_of(self.names, "tarq"), 3)
        with self.assertRaises(ops.ListError):
            ops.position_of(self.names, "Omar")

    def test_sort_ignores_case_and_reverse(self):
        names = ["bob", "Alice", "carl"]
        ops.sort_names(names)
        self.assertEqual(names, ["Alice", "bob", "carl"])
        ops.reverse_names(names)
        self.assertEqual(names, ["carl", "bob", "Alice"])


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "names.json"

    def tearDown(self):
        self.dir.cleanup()

    def test_missing_file_gives_empty_list(self):
        self.assertEqual(load_names(self.path), [])

    def test_save_then_load_keeps_arabic(self):
        save_names(["جابر", "Tarq"], self.path)
        self.assertEqual(load_names(self.path), ["جابر", "Tarq"])

    def test_corrupted_file_is_reported_not_overwritten(self):
        self.path.write_text("{not json", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_names(self.path)
        self.assertEqual(self.path.read_text(encoding="utf-8"), "{not json")

    def test_wrong_shape_is_rejected(self):
        self.path.write_text('{"names": 1}', encoding="utf-8")
        with self.assertRaises(ValueError):
            load_names(self.path)


if __name__ == "__main__":
    unittest.main()
