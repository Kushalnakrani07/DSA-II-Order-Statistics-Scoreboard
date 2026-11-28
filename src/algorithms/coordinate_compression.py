"""
Coordinate Compression for Mapping Arbitrary Scores to Bounded Coordinates.

Academic Characteristics:
- Problem: Fenwick Trees require positive integer indices in a bounded range [1, U].
  Live scoreboards can have floating point scores, negative scores, large values (e.g. 1,000,000,000).
- Solution: Coordinate compression maps unique values to ranks 1 ... U.
- Time Complexity:
  - Initialization: O(U log U) to sort unique scores
  - Forward Lookup (Score -> Index): O(log U) via binary search
  - Backward Lookup (Index -> Score): O(1) via direct array indexing
- Space Complexity: O(U) where U <= N is the number of distinct scores.

Limitation Note for Case Study Viva:
What happens when dynamic, previously unseen scores arrive?
If an update introduces a score that was not in the initial coordinate universe,
the compressor must insert the new value and re-sort (O(U log U)), and the entire
Fenwick Tree frequencies must be rebuilt or mapped dynamically.
"""

from __future__ import annotations

class CoordinateCompressor:
    """
    Compresses an arbitrary set of numeric scores into a 1-indexed dense coordinate space.
    """
    def __init__(self, initial_values=None):
        if initial_values:
            self.unique_values = sorted(list(set(initial_values)))
        else:
            self.unique_values = []

    @property
    def universe_size(self) -> int:
        return len(self.unique_values)

    def add_value(self, val: float | int) -> int:
        """
        Adds a new value dynamically if not already present.
        If present, returns its existing 1-based index in O(log U).
        If absent, inserts into sorted array in O(U) time.
        """
        idx = self.get_exact_index(val)
        if idx is not None:
            return idx

        # Insert keeping sorted order
        low = 0
        high = len(self.unique_values)
        while low < high:
            mid = (low + high) // 2
            if self.unique_values[mid] < val:
                low = mid + 1
            else:
                high = mid
        self.unique_values.insert(low, val)
        return low + 1

    def get_exact_index(self, val: float | int) -> int | None:
        """
        Returns the 1-based index of val if present, else None.
        Time Complexity: O(log U)
        """
        low = 0
        high = len(self.unique_values) - 1
        while low <= high:
            mid = (low + high) // 2
            if self.unique_values[mid] == val:
                return mid + 1
            elif self.unique_values[mid] < val:
                low = mid + 1
            else:
                high = mid - 1
        return None

    def get_strictly_smaller_index(self, val: float | int) -> int:
        """
        Returns the 1-based coordinate of the greatest value strictly smaller than `val`.
        Returns 0 if all coordinates are >= val.
        Time Complexity: O(log U)
        """
        low = 0
        high = len(self.unique_values)
        while low < high:
            mid = (low + high) // 2
            if self.unique_values[mid] < val:
                low = mid + 1
            else:
                high = mid
        # `low` is the count of unique values strictly smaller than val
        return low

    def decompress(self, index: int) -> float | int:
        """
        Converts 1-based coordinate back to original score value.
        Time Complexity: O(1)
        """
        if index < 1 or index > len(self.unique_values):
            raise IndexError(f"Coordinate index {index} out of bounds [1, {len(self.unique_values)}].")
        return self.unique_values[index - 1]
