"""
Fenwick Tree (Binary Indexed Tree) with Binary Lifting for Order Statistics.

Academic Characteristics:
- Maintains frequencies of scores at compressed coordinates [1, U].
- Point Update (Frequency Increment / Decrement): O(log U)
- Prefix Sum (Rank Query): O(log U)
- k-th Smallest Query:
  - Standard Approach: Binary search over prefix queries: O(log^2 U)
  - Optimized Approach implemented here: Fenwick Binary Lifting (Bit Jumping): O(log U)
    Iterates over powers of 2 from highest bit down to 0, accumulating sum and jumping index!
- Space Complexity: O(U) auxiliary space where U is universe size.
"""

from __future__ import annotations

try:
    from .coordinate_compression import CoordinateCompressor
except ImportError:
    from coordinate_compression import CoordinateCompressor

class FenwickTree:
    """
    1-indexed Binary Indexed Tree for prefix frequency sums.
    """
    def __init__(self, size: int):
        self.size = size
        self.tree = [0] * (size + 1)

    def add(self, index: int, delta: int) -> None:
        """
        Adds delta to element at index (1 <= index <= size).
        Time Complexity: O(log size)
        """
        if index < 1 or index > self.size:
            raise IndexError(f"Index {index} out of bounds [1, {self.size}].")
        while index <= self.size:
            self.tree[index] += delta
            index += index & (-index)

    def prefix_sum(self, index: int) -> int:
        """
        Computes sum of frequencies in range [1, index].
        Time Complexity: O(log size)
        """
        if index <= 0:
            return 0
        if index > self.size:
            index = self.size
        total = 0
        while index > 0:
            total += self.tree[index]
            index -= index & (-index)
        return total

    def total_count(self) -> int:
        return self.prefix_sum(self.size)

    def find_kth_coordinate(self, k: int) -> int:
        """
        Finds the smallest 1-based index such that prefix_sum(index) >= k
        using Fenwick Binary Lifting in O(log size) time!
        No binary search required.
        """
        if k < 1 or k > self.total_count():
            raise IndexError(f"Target k={k} out of bounds for total count {self.total_count()}.")

        index = 0
        current_sum = 0
        # Determine highest power of 2 <= size
        highest_power = 1
        while (highest_power << 1) <= self.size:
            highest_power <<= 1

        power = highest_power
        while power > 0:
            next_idx = index + power
            if next_idx <= self.size and current_sum + self.tree[next_idx] < k:
                current_sum += self.tree[next_idx]
                index = next_idx
            power >>= 1

        # The target coordinate is index + 1
        return index + 1


class FenwickScoreboard:
    """
    Scoreboard managing order statistics via Coordinate Compression + Fenwick Tree.
    """
    def __init__(self, initial_scores=None):
        self.raw_scores = list(initial_scores) if initial_scores is not None else []
        self._build_tree()

    def _build_tree(self) -> None:
        """Initializes compressor and Fenwick tree from raw scores."""
        self.compressor = CoordinateCompressor(self.raw_scores)
        u = self.compressor.universe_size
        self.tree = FenwickTree(max(u, 1))
        for score in self.raw_scores:
            idx = self.compressor.get_exact_index(score)
            if idx:
                self.tree.add(idx, 1)

    def size(self) -> int:
        return len(self.raw_scores)

    def add_score(self, score: float | int) -> None:
        """
        Adds a score. If score is previously unseen, dynamically expands compressor.
        Time Complexity: O(log U) if known; O(U + N) rebuild if novel.
        """
        self.raw_scores.append(score)
        existing_idx = self.compressor.get_exact_index(score)
        if existing_idx is not None and existing_idx <= self.tree.size:
            self.tree.add(existing_idx, 1)
        else:
            # Novel score outside compressed universe -> Rebuild required
            self._build_tree()

    def remove_score(self, score: float | int) -> bool:
        """
        Removes one occurrence of score in O(log U).
        """
        try:
            self.raw_scores.remove(score)
        except ValueError:
            return False

        idx = self.compressor.get_exact_index(score)
        if idx is not None:
            self.tree.add(idx, -1)
        return True

    def update_score(self, old_score: float | int, new_score: float | int) -> bool:
        """
        Updates score in O(log U) if both scores in universe, or rebuilds if novel.
        """
        if self.remove_score(old_score):
            self.add_score(new_score)
            return True
        return False

    def find_kth_smallest(self, k: int) -> float | int:
        """
        Finds k-th smallest score using Fenwick Binary Lifting in O(log U) time!
        """
        n = len(self.raw_scores)
        if n == 0:
            raise ValueError("Cannot query k-th smallest score from an empty scoreboard.")
        if k < 1 or k > n:
            raise IndexError(f"Invalid k={k}. Must be between 1 and {n}.")

        coord = self.tree.find_kth_coordinate(k)
        return self.compressor.decompress(coord)

    def find_rank(self, target_score: float | int) -> int:
        """
        Computes Rank = (Scores strictly smaller than target_score) + 1.
        Time Complexity: O(log U) using Fenwick prefix sum.
        """
        if len(self.raw_scores) == 0:
            raise ValueError("Cannot query rank from an empty scoreboard.")

        # Find coordinate of largest unique value strictly smaller than target_score
        coord = self.compressor.get_strictly_smaller_index(target_score)
        strictly_smaller_count = self.tree.prefix_sum(coord)
        return strictly_smaller_count + 1

if __name__ == "__main__":
    print("=" * 65)
    print("  STANDALONE DEMO: APPROACH 3 — FENWICK TREE WITH BINARY LIFTING")
    print("=" * 65)

    sample_scores = [10, 20, 20, 30, 40]
    print(f"\nInitial Scores: {sample_scores}")
    sb = FenwickScoreboard(sample_scores)
    print(f"Compressed unique coordinates: {sb.compressor.unique_values}")

    print("\n--- k-th Smallest Queries (O(log U) via Fenwick Binary Lifting) ---")
    for k in range(1, len(sample_scores) + 1):
        ans = sb.find_kth_smallest(k)
        print(f"  • {k}-th smallest score = {ans}")

    print("\n--- Rank Queries (O(log U) via Fenwick Prefix Sum) ---")
    for s in [10, 20, 25, 30, 40]:
        r = sb.find_rank(s)
        print(f"  • Rank of score {s:<2} = Rank {r}")

    print("\nDynamic Update: updating 20 -> 25")
    sb.update_score(20, 25)
    print(f"  • New 2nd smallest = {sb.find_kth_smallest(2)}")
    print(f"  • New 3rd smallest = {sb.find_kth_smallest(3)}")
    print(f"  • New Rank of 25   = Rank {sb.find_rank(25)}")
    print("=" * 65)

