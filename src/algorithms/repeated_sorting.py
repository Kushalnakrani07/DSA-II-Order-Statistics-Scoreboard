"""
Repeated Sorting Algorithm for Order Statistics.
Baseline reference approach for the live scoreboard.

Academic Characteristics:
- Time Complexity:
  - Add / Append: O(1) amortized
  - Remove / Update: O(N) to locate and remove
  - Find k-th Smallest: O(N log N) to sort, O(1) indexing
  - Find Rank: O(N log N) to sort, O(log N) binary search
- Space Complexity: O(N) auxiliary space for sorted copy
"""

from __future__ import annotations

class RepeatedSortingScoreboard:
    """
    Maintains a list of scores and answers order-statistic queries by
    sorting the collection on demand.
    """
    def __init__(self, initial_scores=None):
        self.scores = list(initial_scores) if initial_scores is not None else []

    def add_score(self, score: float | int) -> None:
        """Appends a new score in O(1) time."""
        self.scores.append(score)

    def remove_score(self, score: float | int) -> bool:
        """
        Removes the first occurrence of the given score.
        Returns True if removed, False if not found.
        Time Complexity: O(N)
        """
        try:
            self.scores.remove(score)
            return True
        except ValueError:
            return False

    def update_score(self, old_score: float | int, new_score: float | int) -> bool:
        """
        Updates a score by removing the old score and adding the new score.
        Time Complexity: O(N)
        """
        if self.remove_score(old_score):
            self.add_score(new_score)
            return True
        return False

    def size(self) -> int:
        """Returns the total number of scores."""
        return len(self.scores)

    def get_sorted_scores(self) -> list[float | int]:
        """
        Returns a newly sorted copy of the scores.
        Time Complexity: O(N log N)
        """
        return sorted(self.scores)

    def find_kth_smallest(self, k: int) -> float | int:
        """
        Finds the k-th smallest score (1-indexed).
        Duplicate scores count separately.

        Time Complexity: O(N log N)
        Edge cases:
        - Empty dataset: raises ValueError
        - Invalid k (< 1 or > N): raises IndexError
        """
        n = len(self.scores)
        if n == 0:
            raise ValueError("Cannot query k-th smallest score from an empty scoreboard.")
        if k < 1 or k > n:
            raise IndexError(f"Invalid k={k}. Must be between 1 and {n}.")

        sorted_arr = self.get_sorted_scores()
        return sorted_arr[k - 1]

    def find_rank(self, target_score: float | int) -> int:
        """
        Finds the rank of a score according to standard competition rules:
        Rank = (Number of scores strictly smaller than target_score) + 1.
        Ties receive identical ranks.

        Time Complexity: O(N log N) sorting + O(log N) binary search
        Edge cases:
        - Empty dataset: raises ValueError
        """
        n = len(self.scores)
        if n == 0:
            raise ValueError("Cannot query rank from an empty scoreboard.")

        sorted_arr = self.get_sorted_scores()
        # Binary search: find the first index where sorted_arr[i] >= target_score
        # This count equals the number of scores strictly smaller than target_score.
        low = 0
        high = n
        while low < high:
            mid = (low + high) // 2
            if sorted_arr[mid] < target_score:
                low = mid + 1
            else:
                high = mid
        strictly_smaller_count = low
        return strictly_smaller_count + 1

if __name__ == "__main__":
    print("=" * 65)
    print("  STANDALONE DEMO: APPROACH 1 — REPEATED SORTING (BASELINE)")
    print("=" * 65)
    
    sample_scores = [10, 20, 20, 30, 40]
    print(f"\nInitial Scores: {sample_scores}")
    sb = RepeatedSortingScoreboard(sample_scores)

    print("\n--- k-th Smallest Queries (O(N log N) TimSort) ---")
    for k in range(1, len(sample_scores) + 1):
        ans = sb.find_kth_smallest(k)
        print(f"  • {k}-th smallest score = {ans}")

    print("\n--- Rank Queries (O(N log N) Sort + O(log N) Binary Search) ---")
    for s in [10, 20, 25, 30, 40]:
        r = sb.find_rank(s)
        print(f"  • Rank of score {s:<2} = Rank {r}")

    print("\nUpdating score: change 30 -> 15")
    sb.update_score(30, 15)
    print(f"New sorted list: {sb.get_sorted_scores()}")
    print(f"New 2nd smallest: {sb.find_kth_smallest(2)}")
    print("=" * 65)

