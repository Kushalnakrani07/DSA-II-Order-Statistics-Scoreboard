import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.algorithms.fenwick_tree import FenwickScoreboard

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
