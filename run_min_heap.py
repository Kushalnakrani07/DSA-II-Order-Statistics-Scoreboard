import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.algorithms.min_heap import CustomMinHeap, MinHeapScoreboard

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
