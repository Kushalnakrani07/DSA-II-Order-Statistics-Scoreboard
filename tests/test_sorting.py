"""
Unit tests for Repeated Sorting Baseline.
"""

import unittest
from src.algorithms.repeated_sorting import RepeatedSortingScoreboard

class TestRepeatedSorting(unittest.TestCase):
    def test_example_from_case_study(self):
        # Scores = [10, 20, 20, 30, 40]
        sb = RepeatedSortingScoreboard([10, 20, 20, 30, 40])
        self.assertEqual(sb.find_kth_smallest(2), 20)
        self.assertEqual(sb.find_kth_smallest(3), 20)
        self.assertEqual(sb.find_rank(20), 2)
        self.assertEqual(sb.find_rank(30), 4)

    def test_empty_and_single(self):
        sb = RepeatedSortingScoreboard([])
        with self.assertRaises(ValueError):
            sb.find_kth_smallest(1)
        with self.assertRaises(ValueError):
            sb.find_rank(10)

        sb.add_score(50)
        self.assertEqual(sb.find_kth_smallest(1), 50)
        self.assertEqual(sb.find_rank(50), 1)

    def test_bounds(self):
        sb = RepeatedSortingScoreboard([10, 20, 30])
        with self.assertRaises(IndexError):
            sb.find_kth_smallest(0)
        with self.assertRaises(IndexError):
            sb.find_kth_smallest(4)

if __name__ == "__main__":
    unittest.main()
