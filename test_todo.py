import tempfile
import unittest
from pathlib import Path

import todo


class TodoTests(unittest.TestCase):
    def test_add_and_done(self):
        items = todo.add([], "milk")
        todo.mark_done(items, 1)
        self.assertEqual(items, [{"text": "milk", "done": True}])

    def test_remove(self):
        items = todo.add(todo.add([], "a"), "b")
        todo.remove(items, 1)
        self.assertEqual([t["text"] for t in items], ["b"])

    def test_clear_done(self):
        items = todo.add(todo.add([], "a"), "b")
        todo.mark_done(items, 1)
        self.assertEqual([t["text"] for t in todo.clear_done(items)], ["b"])

    def test_bad_number(self):
        with self.assertRaises(IndexError):
            todo.mark_done([], 1)
        with self.assertRaises(IndexError):
            todo.remove([{"text": "a", "done": False}], 0)

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "t.json"
            todo.save([{"text": "x", "done": False}], path)
            self.assertEqual(todo.load(path)[0]["text"], "x")

    def test_load_missing_file(self):
        self.assertEqual(todo.load("does-not-exist.json"), [])

    def test_main_adds_task(self):
        with tempfile.TemporaryDirectory() as d:
            path = str(Path(d) / "t.json")
            self.assertEqual(todo.main(["--file", path, "add", "write", "tests"]), 0)
            self.assertEqual(todo.load(path)[0]["text"], "write tests")

    def test_main_bad_number_returns_error(self):
        with tempfile.TemporaryDirectory() as d:
            path = str(Path(d) / "t.json")
            self.assertEqual(todo.main(["--file", path, "done", "5"]), 1)


if __name__ == "__main__":
    unittest.main()
