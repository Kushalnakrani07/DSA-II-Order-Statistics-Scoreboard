"""
Unit tests for Coordinate Compression and Fenwick Tree.
"""

import unittest
from src.algorithms.coordinate_compression import CoordinateCompressor
from src.algorithms.fenwick_tree import FenwickTree, FenwickScoreboard

class TestFenwick(unittest.TestCase):
    def test_coordinate_compression(self):
        raw = [40, 10, 20, 20, 30]
        comp = CoordinateCompressor(raw)
        self.assertEqual(comp.unique_values, [10, 20, 30, 40])
        self.assertEqual(comp.get_exact_index(10), 1)
        self.assertEqual(comp.get_exact_index(20), 2)
        self.assertEqual(comp.get_exact_index(30), 3)
        self.assertEqual(comp.get_exact_index(40), 4)
        self.assertEqual(comp.decompress(2), 20)
        self.assertEqual(comp.get_strictly_smaller_index(25), 2) # 10 and 20 are < 25

    def test_fenwick_binary_lifting(self):
        # 4 unique values, frequencies: [1, 2, 1, 1] for 10, 20, 30, 40
        ft = FenwickTree(4)
        ft.add(1, 1) # val: 10
        ft.add(2, 2) # val: 20 (duplicate)
        ft.add(3, 1) # val: 30
        ft.add(4, 1) # val: 40
        self.assertEqual(ft.prefix_sum(2), 3) # 1 + 2
        self.assertEqual(ft.find_kth_coordinate(1), 1) # 1st is at coord 1
        self.assertEqual(ft.find_kth_coordinate(2), 2) # 2nd is at coord 2
        self.assertEqual(ft.find_kth_coordinate(3), 2) # 3rd is at coord 2
        self.assertEqual(ft.find_kth_coordinate(4), 3) # 4th is at coord 3
        self.assertEqual(ft.find_kth_coordinate(5), 4) # 5th is at coord 4

    def test_case_study_example(self):
        sb = FenwickScoreboard([10, 20, 20, 30, 40])
        self.assertEqual(sb.find_kth_smallest(2), 20)
        self.assertEqual(sb.find_kth_smallest(3), 20)
        self.assertEqual(sb.find_rank(20), 2)
        self.assertEqual(sb.find_rank(30), 4)

    def test_dynamic_novel_score_insertion(self):
        sb = FenwickScoreboard([])
        sb.add_score(50)
        self.assertEqual(sb.find_kth_smallest(1), 50)
        self.assertEqual(sb.find_rank(50), 1)

        sb.add_score(25)
        self.assertEqual(sb.find_kth_smallest(1), 25)
        self.assertEqual(sb.find_kth_smallest(2), 50)
        self.assertEqual(sb.find_rank(50), 2)

        # Duplicate addition
        sb.add_score(25)
        self.assertEqual(sb.find_kth_smallest(1), 25)
        self.assertEqual(sb.find_kth_smallest(2), 25)
        self.assertEqual(sb.find_kth_smallest(3), 50)

        # Removal
        self.assertTrue(sb.remove_score(25))
        self.assertEqual(sb.find_kth_smallest(1), 25)
        self.assertEqual(sb.find_kth_smallest(2), 50)

        # Non-existent removal
        self.assertFalse(sb.remove_score(999))

if __name__ == "__main__":
    unittest.main()
