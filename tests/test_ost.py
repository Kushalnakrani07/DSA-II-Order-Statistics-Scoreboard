"""
Unit tests for Augmented Order-Statistic AVL Tree (Approach 4).
Tests structural invariants, AVL balancing, subtree sizes, and order statistics.
"""

from __future__ import annotations
import unittest
from src.algorithms.order_statistic_tree import OrderStatisticTree, OrderStatisticScoreboard

class TestOrderStatisticTree(unittest.TestCase):
    def _verify_avl_and_size_invariants(self, node):
        """Helper to recursively verify AVL balance and subtree size invariants."""
        if not node:
            return 0, 0

        left_height, left_size = self._verify_avl_and_size_invariants(node.left)
        right_height, right_size = self._verify_avl_and_size_invariants(node.right)

        # Height invariant
        expected_height = 1 + max(left_height, right_height)
        self.assertEqual(node.height, expected_height, f"Node {node.score} height mismatch")

        # Balance factor invariant (-1, 0, 1)
        balance_factor = left_height - right_height
        self.assertIn(balance_factor, (-1, 0, 1), f"Node {node.score} AVL unbalanced (bf={balance_factor})")

        # Size invariant
        expected_size = node.count + left_size + right_size
        self.assertEqual(node.size, expected_size, f"Node {node.score} size invariant violated")

        return node.height, node.size

    def test_tree_invariants_after_sequential_insertions(self):
        """Tests that AVL balance and size invariants hold for worst-case sequential inputs."""
        ost = OrderStatisticTree()
        # Inserting in ascending order forces continuous rotations (RR / RL)
        for i in range(1, 32):
            ost.insert(i)
            self.assertEqual(ost.size(), i)
            self._verify_avl_and_size_invariants(ost.root)

    def test_tree_invariants_after_random_insertions(self):
        ost = OrderStatisticTree()
        values = [50, 20, 70, 10, 30, 60, 80, 25, 35, 65, 75]
        for idx, v in enumerate(values, 1):
            ost.insert(v)
            self.assertEqual(ost.size(), idx)
            self._verify_avl_and_size_invariants(ost.root)

    def test_duplicate_scores_handling(self):
        ost = OrderStatisticTree()
        # Insert 20 three times
        ost.insert(20)
        ost.insert(20)
        ost.insert(20)
        self.assertEqual(ost.size(), 3)
        self.assertEqual(ost.root.count, 3)

        # Delete one occurrence
        self.assertTrue(ost.delete(20))
        self.assertEqual(ost.size(), 2)
        self.assertEqual(ost.root.count, 2)

        # Delete second occurrence
        self.assertTrue(ost.delete(20))
        self.assertEqual(ost.size(), 1)
        self.assertEqual(ost.root.count, 1)

        # Delete third occurrence
        self.assertTrue(ost.delete(20))
        self.assertEqual(ost.size(), 0)
        self.assertIsNone(ost.root)

    def test_deletions_all_node_types(self):
        """Test deleting leaf, single-child, two-children nodes, and root."""
        ost = OrderStatisticTree()
        elements = [20, 10, 30, 5, 15, 25, 35]
        for e in elements:
            ost.insert(e)

        # Delete leaf (5)
        self.assertTrue(ost.delete(5))
        self.assertEqual(ost.size(), 6)
        self._verify_avl_and_size_invariants(ost.root)

        # Delete node with children (30)
        self.assertTrue(ost.delete(30))
        self.assertEqual(ost.size(), 5)
        self._verify_avl_and_size_invariants(ost.root)

        # Delete root (20)
        self.assertTrue(ost.delete(20))
        self.assertEqual(ost.size(), 4)
        self._verify_avl_and_size_invariants(ost.root)

        # Delete non-existent
        self.assertFalse(ost.delete(999))
        self.assertEqual(ost.size(), 4)

    def test_scoreboard_order_statistics(self):
        sb = OrderStatisticScoreboard([10, 20, 20, 30, 40])
        self.assertEqual(sb.size(), 5)

        # k-th smallest
        self.assertEqual(sb.find_kth_smallest(1), 10)
        self.assertEqual(sb.find_kth_smallest(2), 20)
        self.assertEqual(sb.find_kth_smallest(3), 20)
        self.assertEqual(sb.find_kth_smallest(4), 30)
        self.assertEqual(sb.find_kth_smallest(5), 40)

        # Rank queries
        self.assertEqual(sb.find_rank(10), 1)
        self.assertEqual(sb.find_rank(20), 2)
        self.assertEqual(sb.find_rank(25), 4)
        self.assertEqual(sb.find_rank(30), 4)
        self.assertEqual(sb.find_rank(40), 5)

    def test_empty_and_error_handling(self):
        sb = OrderStatisticScoreboard([])
        with self.assertRaises(ValueError):
            sb.find_kth_smallest(1)
        with self.assertRaises(ValueError):
            sb.find_rank(50)

        sb.add_score(100)
        with self.assertRaises(IndexError):
            sb.find_kth_smallest(0)
        with self.assertRaises(IndexError):
            sb.find_kth_smallest(2)

    def test_interleaved_insert_update_delete_invariants(self):
        """Verify AVL invariants and order statistics across mixed negative, float, and duplicate updates."""
        sb = OrderStatisticScoreboard([-5.5, 0, 12.25, 12.25, 42])
        self._verify_avl_and_size_invariants(sb.tree.root)
        self.assertEqual(sb.find_kth_smallest(1), -5.5)
        self.assertEqual(sb.find_kth_smallest(5), 42)

        self.assertTrue(sb.update_score(12.25, 99.5))
        self.assertEqual(sb.find_kth_smallest(5), 99.5)
        self._verify_avl_and_size_invariants(sb.tree.root)

        self.assertTrue(sb.remove_score(-5.5))
        self.assertEqual(sb.size(), 4)
        self.assertEqual(sb.find_rank(0), 1)
        self._verify_avl_and_size_invariants(sb.tree.root)

if __name__ == "__main__":
    unittest.main()
