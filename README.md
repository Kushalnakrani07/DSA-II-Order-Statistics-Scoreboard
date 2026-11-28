# Order Statistics in a Live Scoreboard

**DSA II Mini Project | Case Study No. 05: Order-Statistic Trees & Alternatives**  
**School of FutureTech | ITM Skills University | B.Tech CSE (2025–29)**  
**Semester III : Sprint II**

---

## 1. Problem Statement & Case Study Overview

A live leaderboard receives continuous score updates and must answer dynamic order-statistic queries with low latency:
1. **$k$-th Smallest Score Selection**: Finding the score occupying the $k$-th position in ascending order ($1 \le k \le N$).
2. **Score Rank Query**: Determining the competition rank of a given score value $x$.

Balanced Order-Statistic Trees (OSTs) provide $O(\log N)$ bounds for both operations, but are rarely available in standard language libraries. This investigation formalizes the computational model, defines duplicate-score and tie-handling semantics, and compares practical alternatives:
- **Approach 1 (Baseline)**: Repeated Sorting with Binary Search ($O(N \log N)$ query)
- **Approach 2 (Priority Structure)**: Custom Min-Heap from Scratch ($O(N + k \log N)$ top-$k$ query, $O(N)$ rank query)
- **Approach 3 (Prefix Frequency Tree)**: Coordinate Compression + Binary Indexed Tree (Fenwick Tree) with Binary Lifting ($O(\log U)$ queries)
- **Approach 4 (Theoretical Gold Standard)**: Augmented Order-Statistic AVL Tree ($O(\log N)$ dynamic queries)

---

## 2. Scoreboard Competition Rules

- **Unique Player Identification**: Every player possesses a unique Player ID.
- **Duplicate Score Handling**: Multiple players may have identical scores.
- **$k$-th Smallest Position**: Duplicate scores count separately as distinct positions. For example, given scores $[10, 20, 20, 30, 40]$, the $2^{\text{nd}}$ smallest is $20$, and the $3^{\text{rd}}$ smallest is also $20$.
- **Competition Rank Definition**: 
  $$\text{Rank}(x) = (\text{Number of scores strictly smaller than } x) + 1$$
  Tied players holding identical scores receive identical ranks. For example, with scores $[10, 20, 20, 30, 40]$, $\text{Rank}(10) = 1$, $\text{Rank}(20) = 2$, and $\text{Rank}(30) = 4$.
- **Score Updates**: Updating a player's score removes their previous score and inserts the new score across all underlying structures.
- **Boundary & Error Safety**: Invalid $k$ ($k < 1$ or $k > N$) and queries on empty datasets raise explicit exceptions (`ValueError` / `IndexError`).

---

## 3. Project Structure & Deliverables

```
dsa2-scoreboard-order-statistics/
├── ALGORITHM_DESIGN_DOCUMENT.md     # Deliverable 1: Design Document (Specifications, Pseudocode, Invariants)
├── PROJECT_REPORT.md                # Deliverable 3: 5-7 Page Analytical Academic Report
├── PRESENTATION.md                  # Deliverable 4: 4-Slide Viva Presentation Deck
├── VIVA_PREPARATION_GUIDE.md        # Comprehensive Viva Defense Guide & FAQ
├── README.md                        # Quick Start & Project Summary
├── cli.py                           # Interactive Terminal CLI for Viva Demo
├── generate_charts_svg.py           # Pure-Python Vector SVG Chart Generator
├── benchmark_results.json           # Actual Measured Timings (1K to 100K)
├── assets/                          # Generated Vector SVG Charts
│   ├── kth_query_latency.svg
│   ├── rank_query_latency.svg
│   └── update_latency.svg
├── src/
│   ├── algorithms/
│   │   ├── __init__.py
│   │   ├── repeated_sorting.py      # Approach 1: Sorting baseline + Binary search
│   │   ├── min_heap.py              # Approach 2: Custom Min-Heap from scratch
│   │   ├── coordinate_compression.py# Approach 3a: Coordinate Compressor
│   │   ├── fenwick_tree.py          # Approach 3b: BIT with Fenwick Binary Lifting
│   │   └── order_statistic_tree.py  # Approach 4: Augmented Order-Statistic AVL Tree
│   ├── scoreboard.py                # Scoreboard Manager & Synchronizer
│   ├── dataset_generator.py         # Deterministic & Adversarial generators
│   └── benchmark.py                 # Multi-iteration empirical benchmark engine
└── tests/
    ├── test_sorting.py              # Sorting unit tests
    ├── test_heap.py                 # Min-heap unit tests
    ├── test_fenwick.py              # Fenwick & Binary Lifting unit tests
    ├── test_ost.py                  # Augmented OST AVL Tree & invariants unit tests
    └── test_all_edge_cases.py       # All 10 Case Study edge cases + cross-verification
```

---

## 4. Algorithmic Complexity Comparison

| Metric / Operation | Repeated Sorting | Custom Min-Heap | Fenwick + Coordinate Compression | Augmented OST (AVL Tree) |
| :--- | :---: | :---: | :---: | :---: |
| **Data Structure** | Dynamic Array | Array-based Binary Tree | 1D Prefix Frequency Array | Height-Balanced BST |
| **Insert / Append** | $O(1)$ amortized | $O(\log N)$ | $O(\log U)$ (or $O(U)$ novel) | $O(\log N)$ |
| **Delete / Update** | $O(N)$ | $O(N)$ | $O(\log U)$ | $O(\log N)$ |
| **$k$-th Smallest Query** | $O(N \log N)$ | $O(N + k \log N)$ | **$O(\log U)$** (Binary Lifting) | **$O(\log N)$** |
| **Rank Query** | $O(N \log N) + O(\log N)$ | $O(N)$ (Linear Scan) | **$O(\log U)$** (Prefix Sum) | **$O(\log N)$** |
| **Auxiliary Space** | $O(N)$ | $O(N)$ | $O(U)$ where $U \le N$ | $O(N)$ |
| **Dynamic Range** | Unbounded | Unbounded | Bounded / Known Universe | Unbounded |

---

## 5. Measured Empirical Benchmark Results

Benchmarks were executed on identical, reproducible datasets of increasing scale ($N = 1,000$ to $N = 100,000$). Runtimes represent the average of 3 repeated trials using `time.perf_counter()`:

| Dataset Size ($N$) | Algorithm | $k$-th Query Latency (ms) | Rank Query Latency (ms) | Score Update Latency (ms) |
| :--- | :--- | :---: | :---: | :---: |
| **1,000** | Repeated Sorting | 0.0313 ms | 0.0287 ms | 0.0037 ms |
| | Min-Heap | 0.4702 ms | 0.0104 ms | 0.0030 ms |
| | Fenwick Tree | **0.0015 ms** | **0.0007 ms** | 0.0043 ms |
| | Order-Statistic Tree | **0.0009 ms** | **0.0007 ms** | 0.0047 ms |
| **5,000** | Repeated Sorting | 0.1784 ms | 0.1590 ms | 0.0033 ms |
| | Min-Heap | 2.8732 ms | 0.0504 ms | 0.0038 ms |
| | Fenwick Tree | **0.0015 ms** | **0.0007 ms** | 3.8530 ms (novel) |
| | Order-Statistic Tree | **0.0009 ms** | **0.0008 ms** | 0.0067 ms |
| **10,000** | Repeated Sorting | 0.5063 ms | 0.4969 ms | 0.0288 ms |
| | Min-Heap | 6.2558 ms | 0.0967 ms | 0.0292 ms |
| | Fenwick Tree | **0.0019 ms** | **0.0008 ms** | 0.0315 ms |
| | Order-Statistic Tree | **0.0008 ms** | **0.0007 ms** | 0.0064 ms |
| **50,000** | Repeated Sorting | 3.8113 ms | 3.7801 ms | 0.1393 ms |
| | Min-Heap | 36.1201 ms | 0.4766 ms | 0.1371 ms |
| | Fenwick Tree | **0.0027 ms** | **0.0010 ms** | 0.1359 ms |
| | Order-Statistic Tree | **0.0013 ms** | **0.0009 ms** | 0.0075 ms |
| **100,000** | Repeated Sorting | 8.3793 ms | 8.3208 ms | 0.0507 ms |
| | Min-Heap | 76.9031 ms | 0.9599 ms | 0.0512 ms |
| | Fenwick Tree | **0.0027 ms** *(3,100x speedup)* | **0.0012 ms** *(6,900x speedup)* | 0.0520 ms |
| | Order-Statistic Tree | **0.0015 ms** | **0.0009 ms** | 0.0092 ms |

---

## 6. How to Run the Project (Pure Python)

### 1. Run the Automated Unit Test Suite (Edge Cases & Correctness)
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```
*(All 29 unit tests verify edge cases, AVL balancing, Fenwick lifting, and pass with 0 errors in $< 0.01\text{ s}$, compatible with Python 3.9+).*

### 2. Launch the Interactive Terminal CLI (for Viva Demonstration)
```bash
python3 cli.py
```

### 3. Re-run Empirical Benchmarks & Generate Vector SVG Charts
```bash
python3 generate_charts_svg.py
```
*(Generates `assets/kth_query_latency.svg`, `assets/rank_query_latency.svg`, and `assets/update_latency.svg`).*
