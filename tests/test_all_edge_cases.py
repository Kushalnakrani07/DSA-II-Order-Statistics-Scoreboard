"""
Comprehensive tests covering all 10 required academic edge cases and cross-verification.

Required Cases:
1. Empty input
2. Single score
3. Duplicate scores
4. k-th smallest at k = 1
5. k-th smallest at k = n
6. Invalid k (k < 1 or k > n)
7. Rank of minimum score
8. Rank of maximum score
9. Score update
10. Score update with duplicate values
+ Cross-verification of all 4 algorithms on random workloads.
"""

import unittest
import random
from src.algorithms import (
    RepeatedSortingScoreboard,
    MinHeapScoreboard,
    FenwickScoreboard,
    OrderStatisticScoreboard,
)
from src.scoreboard import ScoreboardManager

class TestScoreboardAllEdgeCases(unittest.TestCase):
    def setUp(self):
        self.algos = [
            ("Repeated Sorting", RepeatedSortingScoreboard),
            ("Min Heap", MinHeapScoreboard),
            ("Fenwick Tree", FenwickScoreboard),
            ("Order-Statistic Tree", OrderStatisticScoreboard),
        ]

    # Case 1: Empty input
    def test_case_1_empty_input(self):
        for name, cls in self.algos:
            sb = cls([])
            with self.assertRaises(ValueError, msg=f"{name} failed on empty kth"):
                sb.find_kth_smallest(1)
            with self.assertRaises(ValueError, msg=f"{name} failed on empty rank"):
                sb.find_rank(100)

    # Case 2: Single score
    def test_case_2_single_score(self):
        for name, cls in self.algos:
            sb = cls([42])
            self.assertEqual(sb.find_kth_smallest(1), 42, f"{name} single kth")
            self.assertEqual(sb.find_rank(42), 1, f"{name} single rank")
            self.assertEqual(sb.find_rank(50), 2, f"{name} rank greater")
            self.assertEqual(sb.find_rank(10), 1, f"{name} rank smaller")

    # Case 3: Duplicate scores
    def test_case_3_duplicate_scores(self):
        # Scores: [10, 20, 20, 30, 40]
        # 2nd smallest = 20, 3rd smallest = 20
        # Rank of 20 = 2, Rank of 30 = 4
        for name, cls in self.algos:
            sb = cls([10, 20, 20, 30, 40])
            self.assertEqual(sb.find_kth_smallest(2), 20, f"{name} kth=2")
            self.assertEqual(sb.find_kth_smallest(3), 20, f"{name} kth=3")
            self.assertEqual(sb.find_rank(20), 2, f"{name} rank of 20")
            self.assertEqual(sb.find_rank(30), 4, f"{name} rank of 30")

    # Case 4: k-th smallest at k = 1 (minimum)
    def test_case_4_kth_at_k_1(self):
        for name, cls in self.algos:
            sb = cls([55, 12, 89, 3, 44])
            self.assertEqual(sb.find_kth_smallest(1), 3, f"{name} min element")

    # Case 5: k-th smallest at k = n (maximum)
    def test_case_5_kth_at_k_n(self):
        scores = [55, 12, 89, 3, 44]
        for name, cls in self.algos:
            sb = cls(scores)
            self.assertEqual(sb.find_kth_smallest(len(scores)), 89, f"{name} max element")

    # Case 6: Invalid k
    def test_case_6_invalid_k(self):
        scores = [10, 20, 30]
        for name, cls in self.algos:
            sb = cls(scores)
            with self.assertRaises(IndexError, msg=f"{name} allowed k=0"):
                sb.find_kth_smallest(0)
            with self.assertRaises(IndexError, msg=f"{name} allowed k=-5"):
                sb.find_kth_smallest(-5)
            with self.assertRaises(IndexError, msg=f"{name} allowed k=4"):
                sb.find_kth_smallest(4)

    # Case 7: Rank of minimum score
    def test_case_7_rank_of_min_score(self):
        scores = [10, 20, 20, 30, 40]
        for name, cls in self.algos:
            sb = cls(scores)
            # Rank of min score must be 1 (0 elements strictly smaller)
            self.assertEqual(sb.find_rank(10), 1, f"{name} min rank")

    # Case 8: Rank of maximum score
    def test_case_8_rank_of_max_score(self):
        scores = [10, 20, 20, 30, 40]
        for name, cls in self.algos:
            sb = cls(scores)
            # Scores strictly smaller than 40: 10, 20, 20, 30 (count 4). Rank = 4 + 1 = 5
            self.assertEqual(sb.find_rank(40), 5, f"{name} max rank")

    # Case 9: Score update
    def test_case_9_score_update(self):
        for name, cls in self.algos:
            sb = cls([10, 20, 30, 40, 50])
            # Update 30 to 15 -> [10, 15, 20, 40, 50]
            success = sb.update_score(30, 15)
            self.assertTrue(success, f"{name} update return status")
            self.assertEqual(sb.find_kth_smallest(2), 15, f"{name} updated kth")
            self.assertEqual(sb.find_rank(20), 3, f"{name} updated rank")

    # Case 10: Score update with duplicate values
    def test_case_10_score_update_with_duplicates(self):
        for name, cls in self.algos:
            sb = cls([10, 20, 20, 20, 30])
            # Update one instance of 20 to 25 -> [10, 20, 20, 25, 30]
            sb.update_score(20, 25)
            self.assertEqual(sb.find_kth_smallest(2), 20, f"{name} duplicate kth 2")
            self.assertEqual(sb.find_kth_smallest(3), 20, f"{name} duplicate kth 3")
            self.assertEqual(sb.find_kth_smallest(4), 25, f"{name} duplicate kth 4")
            self.assertEqual(sb.find_rank(25), 4, f"{name} duplicate rank 25")

    # Cross-Verification across all algorithms
    def test_cross_algorithm_consistency(self):
        rng = random.Random(999)
        sample_scores = [rng.randint(1, 100) for _ in range(50)]
        ref = RepeatedSortingScoreboard(sample_scores)
        heap = MinHeapScoreboard(sample_scores)
        fenwick = FenwickScoreboard(sample_scores)
        ost = OrderStatisticScoreboard(sample_scores)

        # Test 20 random k-th queries
        for _ in range(20):
            k = rng.randint(1, 50)
            expected = ref.find_kth_smallest(k)
            self.assertEqual(heap.find_kth_smallest(k), expected, f"Heap mismatch at k={k}")
            self.assertEqual(fenwick.find_kth_smallest(k), expected, f"Fenwick mismatch at k={k}")
            self.assertEqual(ost.find_kth_smallest(k), expected, f"OST mismatch at k={k}")

        # Test 20 random rank queries
        for _ in range(20):
            target = rng.randint(0, 105)
            expected = ref.find_rank(target)
            self.assertEqual(heap.find_rank(target), expected, f"Heap rank mismatch at {target}")
            self.assertEqual(fenwick.find_rank(target), expected, f"Fenwick rank mismatch at {target}")
            self.assertEqual(ost.find_rank(target), expected, f"OST rank mismatch at {target}")

    # Test ScoreboardManager
    def test_scoreboard_manager_workflow(self):
        manager = ScoreboardManager()
        manager.add_player("P01", "Alice", 100)
        manager.add_player("P02", "Bob", 200)
        manager.add_player("P03", "Charlie", 200)
        manager.add_player("P04", "Diana", 300)

        # Bob & Charlie have same score 200 -> same rank = 2
        table = manager.get_scoreboard_table()
        p_ranks = {row["name"]: row["rank"] for row in table}
        self.assertEqual(p_ranks["Alice"], 1)
        self.assertEqual(p_ranks["Bob"], 2)
        self.assertEqual(p_ranks["Charlie"], 2)
        self.assertEqual(p_ranks["Diana"], 4)

        # Update Bob's score
        manager.update_player_score("P02", 50)
        # Alice is now rank 2, Bob is rank 1
        table2 = manager.get_scoreboard_table()
        p_ranks2 = {row["name"]: row["rank"] for row in table2}
        self.assertEqual(p_ranks2["Bob"], 1)
        self.assertEqual(p_ranks2["Alice"], 2)

if __name__ == "__main__":
    unittest.main()
