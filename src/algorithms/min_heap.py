"""
Custom Min-Heap Implementation from Scratch for Order Statistics.

Academic Characteristics:
- Implemented without using python's built-in `heapq` module.
- Min-Heap Property: For every node i, heap[i] <= heap[left_child(i)] and heap[i] <= heap[right_child(i)].
- Time Complexity:
  - Push / Insert: O(log N)
  - Extract Min: O(log N)
  - Build Heap: O(N) using Floyd's algorithm
  - Find k-th Smallest: O(N + k log N) by building heap and extracting min k times
  - Find Rank: O(N) linear scan! (Fundamental limitation explained below)
- Space Complexity: O(N) auxiliary space.

Limitation Note for Case Study Viva:
Why is a heap alone insufficient for arbitrary rank queries?
A heap satisfies a partial order (parent <= children). There is NO total ordering
between siblings, cousins, or across subtrees at the same depth. Therefore,
determining how many elements are strictly smaller than an arbitrary value x
cannot prune subtrees in O(log N); it requires inspecting every node, degrading to O(N).
"""

from __future__ import annotations

class CustomMinHeap:
    """
    Zero-indexed binary min-heap implemented from first principles.
    """
    def __init__(self, elements=None):
        self.heap = []
        if elements:
            self.build_heap(elements)

    def size(self) -> int:
        return len(self.heap)

    def is_empty(self) -> bool:
        return len(self.heap) == 0

    def peek(self) -> float | int:
        if self.is_empty():
            raise IndexError("Peek from an empty heap.")
        return self.heap[0]

    def push(self, val: float | int) -> None:
        """Inserts an element and restores min-heap property in O(log N)."""
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)

    def pop(self) -> float | int:
        """Removes and returns the minimum element in O(log N)."""
        if self.is_empty():
            raise IndexError("Pop from an empty heap.")
        min_val = self.heap[0]
        last_val = self.heap.pop()
        if not self.is_empty():
            self.heap[0] = last_val
            self._sift_down(0)
        return min_val

    def build_heap(self, elements: list) -> None:
        """
        Builds heap in O(N) time using bottom-up sift-down (Floyd's algorithm).
        """
        self.heap = list(elements)
        # Start from the last non-leaf node down to root
        for i in range((len(self.heap) // 2) - 1, -1, -1):
            self._sift_down(i)

    def _sift_up(self, index: int) -> None:
        parent = (index - 1) // 2
        while index > 0 and self.heap[index] < self.heap[parent]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index - 1) // 2

    def _sift_down(self, index: int) -> None:
        n = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest != index:
                self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
                index = smallest
            else:
                break


class MinHeapScoreboard:
    """
    Scoreboard algorithm using Min-Heap for k-th smallest queries.
    """
    def __init__(self, initial_scores=None):
        self.scores = list(initial_scores) if initial_scores is not None else []

    def add_score(self, score: float | int) -> None:
        self.scores.append(score)

    def remove_score(self, score: float | int) -> bool:
        try:
            self.scores.remove(score)
            return True
        except ValueError:
            return False

    def update_score(self, old_score: float | int, new_score: float | int) -> bool:
        if self.remove_score(old_score):
            self.add_score(new_score)
            return True
        return False

    def size(self) -> int:
        return len(self.scores)

    def find_kth_smallest(self, k: int) -> float | int:
        """
        Finds the k-th smallest score using Min-Heap extraction.
        Time Complexity: O(N + k log N)
        - O(N) to build the min-heap
        - O(k log N) to extract k-1 minimum elements
        """
        n = len(self.scores)
        if n == 0:
            raise ValueError("Cannot query k-th smallest score from an empty scoreboard.")
        if k < 1 or k > n:
            raise IndexError(f"Invalid k={k}. Must be between 1 and {n}.")

        # Clone and build heap in O(N)
        temp_heap = CustomMinHeap(self.scores)
        result = None
        for _ in range(k):
            result = temp_heap.pop()
        return result

    def find_rank(self, target_score: float | int) -> int:
        """
        Finds rank of target_score: (Count of scores strictly smaller) + 1.
        Because a heap lacks total order across siblings, finding rank
        requires O(N) inspection.
        """
        if len(self.scores) == 0:
            raise ValueError("Cannot query rank from an empty scoreboard.")

        count = 0
        for score in self.scores:
            if score < target_score:
                count += 1
        return count + 1

if __name__ == "__main__":
    print("=" * 65)
    print("  STANDALONE DEMO: APPROACH 2 — CUSTOM MIN-HEAP FROM SCRATCH")
    print("=" * 65)
    
    # 1. Direct Heap Demonstration
    print("\n[1] Testing CustomMinHeap (Heap Sort / Extract Min):")
    raw_elements = [45, 20, 10, 80, 5, 30]
    print(f"  Input elements to build heap: {raw_elements}")
    heap = CustomMinHeap(raw_elements)
    print(f"  Min element at top (peek): {heap.peek()}")
    
    extracted = []
    while not heap.is_empty():
        extracted.append(heap.pop())
    print(f"  Extracted elements in order: {extracted}")

    # 2. Scoreboard Demonstration with Duplicates
    print("\n[2] Testing MinHeapScoreboard (Case Study Example):")
    sample_scores = [10, 20, 20, 30, 40]
    print(f"  Initial Scoreboard: {sample_scores}")
    sb = MinHeapScoreboard(sample_scores)

    print("\n  --- k-th Smallest Queries (O(N + k log N)) ---")
    for k in range(1, len(sample_scores) + 1):
        ans = sb.find_kth_smallest(k)
        print(f"  • {k}-th smallest score = {ans}")

    print("\n  --- Rank Queries (O(N) Linear Scan) ---")
    test_scores = [10, 20, 25, 30, 40]
    for s in test_scores:
        r = sb.find_rank(s)
        print(f"  • Rank of score {s:<2} = Rank {r}")

    print("\n[3] Academic Limitation Note:")
    print("  Notice that finding rank requires an O(N) linear scan across all nodes")
    print("  because a heap does NOT maintain total ordering across sibling subtrees!")
    print("=" * 65)

