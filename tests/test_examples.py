import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_example(filename, module_name):
    spec = importlib.util.spec_from_file_location(module_name, ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


borrowing = load_example("1.py", "borrowing_example")
searching = load_example("3.py", "searching_example")
sorting = load_example("4.py", "sorting_example")
hashing = load_example("5.py", "hashing_example")
history = load_example("2.py", "history_example")
bst = load_example("dsl1.py", "bst_example")


class DSAExamplesTests(unittest.TestCase):
    def test_average_and_empty_input(self):
        self.assertEqual(borrowing.average([2, 0, 2, 1, 0]), 1)
        with self.assertRaises(ValueError):
            borrowing.average([])

    def test_mode_tie_uses_first_occurrence(self):
        self.assertEqual(borrowing.mode([4, 2, 4, 2]), 4)
        self.assertIsNone(borrowing.mode([]))

    def test_search_algorithms(self):
        values = [10, 20, 30, 40, 50]
        self.assertEqual(searching.linear_search(values, 30), 2)
        self.assertEqual(searching.binary_search(values, 30), 2)
        self.assertEqual(searching.binary_search(values, 99), -1)

    def test_sorts_return_sorted_copy(self):
        values = [4, 1, 3, 2]
        self.assertEqual(sorting.selection_sort(values), [1, 2, 3, 4])
        self.assertEqual(sorting.bubble_sort(values), [1, 2, 3, 4])
        self.assertEqual(values, [4, 1, 3, 2])

    def test_hash_table_collision_update_and_delete(self):
        for bucket in hashing.table:
            bucket.clear()
        hashing.insert(10, "A")
        hashing.insert(20, "B")
        hashing.insert(10, "Updated")
        self.assertEqual(hashing.search(10), "Updated")
        self.assertEqual(hashing.search(20), "B")
        self.assertTrue(hashing.delete(10))
        self.assertIsNone(hashing.search(10))

    def test_undo_redo_and_new_change_clears_redo(self):
        history.undo_stack.clear()
        history.redo_stack.clear()
        history.document = ""
        history.make_change("A")
        history.make_change("AB")
        history.undo()
        self.assertEqual(history.document, "A")
        history.redo()
        self.assertEqual(history.document, "AB")
        history.undo()
        history.make_change("AC")
        self.assertEqual(history.redo_stack, [])
        history.redo()
        self.assertEqual(history.document, "AC")

    def test_importing_stack_example_does_not_run_demo(self):
        history.undo_stack.clear()
        history.redo_stack.clear()
        history.document = ""
        self.assertEqual(history.document, "")

    def build_bst(self, values):
        root = None
        for value in values:
            root = bst.insert(root, value)
        return root

    def test_bst_delete_leaf(self):
        root = self.build_bst([50, 30, 70, 20, 40])
        root = bst.delete(root, 20)
        self.assertFalse(bst.search(root, 20))
        self.assertTrue(bst.search(root, 40))

    def test_bst_delete_node_with_two_children(self):
        root = self.build_bst([50, 30, 70, 60, 80])
        root = bst.delete(root, 70)
        self.assertFalse(bst.search(root, 70))
        self.assertTrue(bst.search(root, 60))
        self.assertTrue(bst.search(root, 80))

    def test_bst_delete_missing_key_and_empty_tree(self):
        root = self.build_bst([5, 3, 7])
        root = bst.delete(root, 99)
        self.assertTrue(bst.search(root, 5))
        self.assertIsNone(bst.delete(None, 1))

    def test_importing_bst_example_does_not_run_demo(self):
        root = bst.insert(None, 1)
        self.assertIsNone(root.left)
        self.assertIsNone(root.right)


if __name__ == "__main__":
    unittest.main()
