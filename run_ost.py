import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.algorithms.order_statistic_tree import OrderStatisticScoreboard

if __name__ == "__main__":
    print("=" * 65)
    print("  STANDALONE DEMO: APPROACH 4 — AUGMENTED ORDER-STATISTIC AVL TREE")
    print("=" * 65)

    sample_scores = [10, 20, 20, 30, 40]
    print(f"\nInitial Scores: {sample_scores}")
    sb = OrderStatisticScoreboard(sample_scores)
    print(f"Total elements in augmented tree: {sb.size()}")

    print("\n--- k-th Smallest Queries (O(log N) via Subtree Sizes) ---")
    for k in range(1, len(sample_scores) + 1):
        ans = sb.find_kth_smallest(k)
        print(f"  • {k}-th smallest score = {ans}")

    print("\n--- Rank Queries (O(log N) via Left Subtree Sizes) ---")
    for s in [10, 20, 25, 30, 40]:
        r = sb.find_rank(s)
        print(f"  • Rank of score {s:<2} = Rank {r}")

    print("\nOpen-Universe Dynamic Test: Inserting floating point score 25.5")
    sb.add_score(25.5)
    print(f"  • New size = {sb.size()}")
    print(f"  • Rank of 25.5 = Rank {sb.find_rank(25.5)}")
    print(f"  • 4th smallest score = {sb.find_kth_smallest(4)}")
    print("=" * 65)
