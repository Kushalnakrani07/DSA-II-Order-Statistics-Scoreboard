import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.algorithms.repeated_sorting import RepeatedSortingScoreboard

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
