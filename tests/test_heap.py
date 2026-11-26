"""
Unit tests for Custom Min-Heap implementation and MinHeapScoreboard.
"""

import unittest
from src.algorithms.min_heap import CustomMinHeap, MinHeapScoreboard

class TestMinHeap(unittest.TestCase):
    def test_heap_operations(self):
        heap = CustomMinHeap()
        self.assertTrue(heap.is_empty())
        
        elements = [45, 20, 10, 80, 5, 30]
        for x in elements:
            heap.push(x)

        sorted_extracted = []
        while not heap.is_empty():
            sorted_extracted.append(heap.pop())
        self.assertEqual(sorted_extracted, sorted(elements))

    def test_build_heap(self):
        heap = CustomMinHeap([40, 10, 30, 20, 20])
        self.assertEqual(heap.peek(), 10)

    def test_scoreboard_case_study(self):
        sb = MinHeapScoreboard([10, 20, 20, 30, 40])
        self.assertEqual(sb.find_kth_smallest(2), 20)
        self.assertEqual(sb.find_kth_smallest(3), 20)
        self.assertEqual(sb.find_rank(20), 2)
        self.assertEqual(sb.find_rank(30), 4)

    def test_invalid_k(self):
        sb = MinHeapScoreboard([10, 20])
        with self.assertRaises(IndexError):
            sb.find_kth_smallest(3)
        with self.assertRaises(IndexError):
            sb.find_kth_smallest(0)

if __name__ == "__main__":
    unittest.main()
