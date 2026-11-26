# Order Statistics in a Live Scoreboard
## Academic Presentation Summary (4-Slide Viva Deck)
**DSA II Mini Project | Case Study No. 05 | ITM Skills University**

---

### Slide 1: Problem Scenario & Core Objectives

- **The Real-World Scenario**:
  High-throughput gaming and competitive systems receive thousands of score mutations per second and must answer two critical queries with zero lag:
  1. *Selection Query*: Find the $k$-th smallest score ($1 \le k \le N$).
  2. *Rank Query*: Find the competition rank of any target score $x$.
- **The Core Academic Dilemma**:
  Balanced Order-Statistic Trees (OSTs) provide $O(\log N)$ bounds but are missing from standard runtime libraries. How do practical alternative data structures compare?
- **Competition & Tie-Breaking Rules**:
  - $\text{Rank}(x) = (\text{Count of scores } < x) + 1$.
  - Players with tied scores receive identical ranks.
  - Duplicate scores count separately when querying $k$-th smallest (e.g. $[10, 20, 20, 30] \implies 2^{\text{nd}} \text{ and } 3^{\text{rd}} \text{ are } 20$; $\text{Rank}(30)=4$).
- **Deliverables**:
  - Modular algorithm implementations from scratch in Python.
  - Interactive Web Dashboard + Terminal CLI.
  - Reproducible empirical benchmarks from $1,000$ to $100,000$ elements.
  - [View Complete Project Documentation](README.md) | [View Full Analytical Report](PROJECT_REPORT.md)

---

### Slide 2: Algorithmic Alternatives & Theoretical Trade-Offs

| Algorithm | $k$-th Smallest | Score Rank Query | Point Update | Key Strength | Fatal Limitation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Repeated Sorting** *(Baseline)* | $O(N \log N)$ | $O(N \log N)$ | $O(1)$ append | Trivial to implement; baseline reference. | Unusable under heavy query traffic. |
| **Custom Min-Heap** *(Scratch)* | $O(N + k \log N)$ | $O(N)$ *(Linear)* | $O(\log N)$ | Outstanding for top-$k$ when $k \ll N$. | **No sibling ordering**: Rank requires scanning all $N$ nodes! |
| **Fenwick + Compression** | $O(\log U)$ | $O(\log U)$ | $O(\log U)$ | Ultra-fast bitwise binary lifting ($< 3\mu s$). | **Static universe**: Unseen score requires $O(U \log U)$ rebuild. |
| **Augmented OST (AVL)** | $O(\log N)$ | $O(\log N)$ | $O(\log N)$ | Fully dynamic; no universe restrictions. | Higher pointer overhead and code complexity. |

- **Viva Highlight (Fenwick Binary Lifting)**:
  Avoids nested $O(\log^2 U)$ binary searches by iterating power-of-two bits from MSB down to 0, directly locating the $k$-th smallest index in $O(\log U)$ time.

---

### Slide 3: Empirical Evidence & Benchmark Insights

**Measured Latency Across Scaling Sizes ($N = 1,000$ to $100,000$)**:
- Measured using high-resolution monotonic timer `time.perf_counter()`.
- Tested on identical deterministic datasets with multi-iteration averaging.

```
k-th Smallest Query Runtime at N = 100,000:
Repeated Sorting:   8.379 ms   (O(N log N) baseline)
Min-Heap:          76.903 ms   (O(N + k log N) across arbitrary k)
Fenwick Tree:       0.0027 ms  (3,100x faster than Sorting!)
Order-Statistic:    0.0015 ms  (Optimal logarithmic walk)

Rank Query Runtime at N = 100,000:
Repeated Sorting:   8.321 ms
Min-Heap:           0.960 ms   (Linear scan degradation)
Fenwick Tree:       0.0012 ms  (O(log U) prefix sum)
Order-Statistic:    0.0009 ms  (O(log N) tree walk)
```

- **Visual Evidence**:
  - Vector SVG Charts generated in `assets/`: [kth_query_latency.svg](assets/kth_query_latency.svg) and [rank_query_latency.svg](assets/rank_query_latency.svg).
- **Correctness Verification**:
  - Automated test suite covering 22 units across all 10 edge cases passing with 100% equivalence.

---

### Slide 4: Final Recommendation & Viva Defense

- **Definitive Engineering Recommendations**:
  1. **Known / Bounded Score Domain** (e.g. Games, Academic Grades 0–1,000):
     👉 **Choose Coordinate-Compressed Fenwick Tree with Binary Lifting**.
     Guarantees microsecond-level query speed with flat array memory efficiency.
  2. **Top-K Only Streaming Platforms** ($k \le 20$, No Arbitrary Rank):
     👉 **Choose Min-Heap of Size $k$**.
  3. **Continuous / Open-Universe Platforms** (Real-valued / High-Precision Scores):
     👉 **Choose Augmented Order-Statistic AVL / Red-Black Tree**.
     Eliminates coordinate re-sorting and scales uniformly to millions of dynamic updates.
- **Key Viva Defense Answers**:
  - *Why not Heaps for rank?* Heap order is partial along ancestry; siblings and cousins are unconstrained, requiring $O(N)$ full search.
  - *Why not Fenwick everywhere?* Dynamic unknown values force $O(U \log U)$ re-sorting and $O(U)$ tree rebuilding.
  - *How do ties behave?* Equal scores receive identical rank; rank equals strictly smaller scores $+ 1$.
