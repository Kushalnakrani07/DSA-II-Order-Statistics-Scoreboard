# ALGORITHM DESIGN DOCUMENT
## CASE STUDY NO. 05: ORDER STATISTICS IN A LIVE SCOREBOARD
**Topic: Order-Statistic Trees & Alternatives**  
**Course:** Data Structures and Algorithms II (DSA II)  
**Program:** B.Tech Computer Science & Engineering (2025–29) | Semester III : Sprint II  
**Institution:** ITM Skills University, School of FutureTech  

---

## 1. Problem Definition & Mathematical Model

### 1.1 Context & Real-World Setting
A live scoreboard system receives continuous score updates for players and must support dynamic order-statistic queries:
1. Finding the $k$-th smallest score among currently active players.
2. Determining the competition rank of any given score.

In high-throughput environments (e.g., esports leaderboards, algorithmic trading, grading systems), point updates occur continuously alongside frequent read queries. Standard arrays require expensive $O(N \log N)$ sorting per query, while standard hash maps or heaps do not maintain total order across subtrees. Balanced Order-Statistic Trees (such as augmented AVL or Red-Black trees) achieve $O(\log N)$ for all operations, but are not built into standard language libraries. This investigation designs, implements, and evaluates practical alternative data structures to solve this problem.

### 1.2 Mathematical Formulation
Let the scoreboard be a dynamic multiset:
$$\mathcal{S} = \{ (p_i, s_i) \mid 1 \le i \le N, \, p_i \in \mathcal{P}, \, s_i \in \mathbb{R} \}$$
where $\mathcal{P}$ is the set of unique player IDs and $s_i$ is player $p_i$'s numerical score.

The multiset of scores is:
$$M = [s_1, s_2, \dots, s_N]$$

Let $\text{sorted}(M) = [v_1, v_2, \dots, v_N]$ such that $v_1 \le v_2 \le \dots \le v_N$.

---

## 2. Input and Output Specification

### 2.1 Supported Operations

| Operation | Input Parameters | Output / Side Effect | Edge Case / Error Condition |
| :--- | :--- | :--- | :--- |
| **AddPlayer** | $p \in \mathcal{P}$ (string), $s \in \mathbb{R}$ (float/int) | Player added to multiset $\mathcal{S}$ | Error if $p$ already exists in $\mathcal{S}$ |
| **UpdateScore** | $p \in \mathcal{P}$ (string), $s_{\text{new}} \in \mathbb{R}$ | Old score removed, $s_{\text{new}}$ inserted | Error if $p \notin \mathcal{S}$ |
| **DeletePlayer** | $p \in \mathcal{P}$ (string) | $(p, s)$ removed from $\mathcal{S}$ | Error if $p \notin \mathcal{S}$ |
| **FindKthSmallest** | $k \in \mathbb{Z}^+$ ($1$-indexed) | Value $v_k \in \mathbb{R}$ from $\text{sorted}(M)$ | Error if $N=0$ (`ValueError`) or $k < 1$ or $k > N$ (`IndexError`) |
| **FindRank** | $x \in \mathbb{R}$ (target score) | $\text{Rank} \in \mathbb{Z}^+$ ($1$-indexed) | Error if $N=0$ (`ValueError`) |

### 2.2 Strict Tie-Breaking & Duplicate Rules
- **Rule 1 (Duplicate Counts for Selection)**:
  Duplicate scores count separately when querying the $k$-th smallest score. Each player record occupies an index position in the sorted multiset sequence.
- **Rule 2 (Competition Rank Definition)**:
  $$\text{Rank}(x) = 1 + \sum_{s \in M} \mathbb{I}(s < x)$$
  where $\mathbb{I}(\text{condition})$ evaluates to $1$ if true, $0$ otherwise.
  - Players with equal scores receive the identical rank.
  - The rank of the minimum score in the system is always $1$.
  - Example: For $M = [10, 20, 20, 30, 40]$:
    - $k=1 \implies 10$
    - $k=2 \implies 20$
    - $k=3 \implies 20$
    - $k=4 \implies 30$
    - $k=5 \implies 40$
    - $\text{Rank}(10) = 0 + 1 = 1$
    - $\text{Rank}(20) = 1 + 1 = 2$
    - $\text{Rank}(30) = 3 + 1 = 4$
    - $\text{Rank}(40) = 4 + 1 = 5$

---

## 3. Data Structure Choices & Justification

### 3.1 Approach 1: Repeated Sorting (Baseline Reference)
- **Data Structure**: Contiguous Dynamic Array (`list`).
- **Justification**: Serves as the ground-truth correctness reference. While inefficient for large datasets under heavy read workloads ($O(N \log N)$), it provides $O(1)$ amortized append and straightforward verification.

### 3.2 Approach 2: Custom Min-Heap from Scratch
- **Data Structure**: Binary Min-Heap implemented from first principles using an array representation.
- **Justification**: Binary heaps are standard for top-$k$ priority queries. Floyd's algorithm builds a heap in $O(N)$ time, and extracting the minimum $k$ times finds the $k$-th smallest element in $O(N + k \log N)$.
- **Theoretical Limitation Highlight**:
  A heap maintains partial order ($A[i] \le A[2i+1]$ and $A[i] \le A[2i+2]$). There is **no horizontal order** between siblings or across subtrees. To compute the rank of an arbitrary value $x$ (counting scores $< x$), one cannot prune subtrees, forcing a full linear traversal ($O(N)$).

### 3.3 Approach 3: Coordinate Compression + Fenwick Tree
- **Data Structures**:
  1. *Coordinate Compressor*: Sorted unique universe array $U$ mapping scores to discrete coordinates $1 \dots |U|$.
  2. *Fenwick Tree (Binary Indexed Tree)*: 1D array of prefix frequencies where index $i$ covers range $[i - 2^{\text{LSB}(i)} + 1, i]$.
- **Justification**:
  Prefix sums give the rank directly in $O(\log |U|)$ time. Furthermore, **Fenwick Binary Lifting** achieves $k$-th smallest queries in pure $O(\log |U|)$ bit-manipulation time without nested binary searches.
- **Theoretical Limitation Highlight**:
  Coordinate compression assumes a known or bounded universe. When an online update introduces a novel score outside the compressed universe, the unique keys must be re-sorted in $O(U \log U)$ and the Fenwick tree rebuilt in $O(U)$.

### 3.4 Approach 4: Augmented Order-Statistic AVL Tree (Gold Standard)
- **Data Structure**: Self-balancing AVL Binary Search Tree where every node stores:
  - `score`: key value
  - `count`: frequency of duplicates
  - `height`: height for balance factor
  - `size`: total items in subtree ($\text{size} = \text{count} + \text{size}(\text{left}) + \text{size}(\text{right})$)
- **Justification**:
  Directly addresses the case study topic ("Order-Statistic Trees & Alternatives"). Provides worst-case $O(\log N)$ dynamic insertions, deletions, $k$-th smallest selections, and rank queries without pre-known universes.

---

## 4. Pseudocode & Algorithmic Design

### 4.1 Repeated Sorting
```text
Algorithm RepeatedSorting:
  procedure AddScore(score):
    scores.append(score)

  procedure FindKthSmallest(k):
    if len(scores) == 0: raise ValueError
    if k < 1 or k > len(scores): raise IndexError
    sorted_arr = Sort(scores)
    return sorted_arr[k - 1]

  procedure FindRank(target_score):
    if len(scores) == 0: raise ValueError
    sorted_arr = Sort(scores)
    // Binary search for first index where sorted_arr[mid] >= target_score
    low = 0, high = len(sorted_arr)
    while low < high:
      mid = (low + high) // 2
      if sorted_arr[mid] < target_score:
        low = mid + 1
      else:
        high = mid
    return low + 1
```

### 4.2 Custom Min-Heap
```text
Algorithm MinHeap:
  procedure BuildHeap(elements):
    heap = copy(elements)
    for i from (len(heap) // 2) - 1 down to 0:
      SiftDown(i)

  procedure SiftDown(i):
    while True:
      smallest = i
      left = 2*i + 1, right = 2*i + 2
      if left < len(heap) and heap[left] < heap[smallest]: smallest = left
      if right < len(heap) and heap[right] < heap[smallest]: smallest = right
      if smallest != i:
        swap(heap[i], heap[smallest])
        i = smallest
      else:
        break

  procedure FindKthSmallest(k):
    temp_heap = BuildHeap(scores)
    for step from 1 to k - 1:
      temp_heap.PopMin()
    return temp_heap.PopMin()

  procedure FindRank(target_score):
    count = 0
    for score in scores:
      if score < target_score:
        count += 1
    return count + 1
```

### 4.3 Coordinate Compression + Fenwick Tree with Binary Lifting
```text
Algorithm FenwickWithBinaryLifting:
  procedure Add(index, delta):
    while index <= size:
      tree[index] += delta
      index += index & (-index)

  procedure PrefixSum(index):
    total = 0
    while index > 0:
      total += tree[index]
      index -= index & (-index)
    return total

  // O(log U) Selection via Bit Jumping (Binary Lifting)
  procedure FindKthCoordinate(k):
    index = 0
    current_sum = 0
    power = highest_power_of_2_le(size)
    while power > 0:
      next_idx = index + power
      if next_idx <= size and (current_sum + tree[next_idx]) < k:
        current_sum += tree[next_idx]
        index = next_idx
      power >>= 1
    return index + 1

  procedure FindKthSmallest(k):
    coord = FindKthCoordinate(k)
    return compressor.Decompress(coord)

  procedure FindRank(target_score):
    coord = compressor.GetStrictlySmallerCoord(target_score)
    return PrefixSum(coord) + 1
```

### 4.4 Augmented Order-Statistic AVL Tree
```text
Algorithm AugmentedOST:
  procedure UpdateNode(node):
    node.height = 1 + max(Height(node.left), Height(node.right))
    node.size = node.count + Size(node.left) + Size(node.right)

  procedure FindKthSmallest(node, k):
    left_sz = Size(node.left)
    if k <= left_sz:
      return FindKthSmallest(node.left, k)
    else if k <= left_sz + node.count:
      return node.score
    else:
      return FindKthSmallest(node.right, k - left_sz - node.count)

  procedure FindRank(node, target_score):
    if node is None:
      return 0
    if target_score == node.score:
      return Size(node.left)
    else if target_score < node.score:
      return FindRank(node.left, target_score)
    else:
      return Size(node.left) + node.count + FindRank(node.right, target_score)
```

---

## 5. Correctness Reasoning & Invariants

1. **Repeated Sorting**:
   - *Invariant*: Sorting permutes elements into a monotonically non-decreasing order ($A[0] \le A[1] \dots \le A[N-1]$).
   - *Selection*: The element at $A[k-1]$ is greater than or equal to exactly $k-1$ elements.
   - *Rank*: Binary search (`bisect_left`) returns the index of the first element $\ge x$, which strictly equals the count of elements $< x$. Rank is $\text{index} + 1$.
2. **Min-Heap**:
   - *Invariant*: Every subtree rooted at index $i$ satisfies $\text{val}(i) \le \text{val}(\text{children}(i))$.
   - *Selection*: Repeatedly popping the root yields elements in ascending order. Popping $k$ times guarantees the $k$-th smallest value is returned.
3. **Fenwick Binary Lifting**:
   - *Invariant*: Tree cell `tree[idx]` stores the exact frequency sum of elements in the interval $(idx - 2^{\text{LSB}(idx)}, idx]$.
   - *Binary Lifting*: Traverses powers of 2 from highest to lowest. Accumulates greedy prefix sums without exceeding $k-1$. Terminates exactly at the index preceding the threshold coordinate.
4. **Order-Statistic AVL Tree**:
   - *Invariant*: Binary search invariant ($\text{left} < \text{root} < \text{right}$) and balance invariant ($|\text{bf}| \le 1$). Node size invariant: $\text{size} = \text{count} + \text{size}(\text{left}) + \text{size}(\text{right})$.
   - *Selection & Rank*: Binary search decisions match subtree counts with mathematical induction.

---

## 6. Time & Space Complexity Summary

| Algorithm | Build / Init | Insert / Add | Delete / Update | $k$-th Smallest Query | Rank Query | Auxiliary Space |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Repeated Sorting** | $O(N)$ | $O(1)$ amortized | $O(N)$ | $O(N \log N)$ | $O(N \log N)$ | $O(N)$ |
| **Custom Min-Heap** | $O(N)$ | $O(\log N)$ | $O(N)$ | $O(N + k \log N)$ | $O(N)$ (Linear scan) | $O(N)$ |
| **Fenwick + Compression** | $O(U \log U + N)$ | $O(\log U)$ | $O(\log U)$ | $O(\log U)$ | $O(\log U)$ | $O(U)$ |
| **Augmented OST (AVL)** | $O(N \log N)$ | $O(\log N)$ | $O(\log N)$ | $O(\log N)$ | $O(\log N)$ | $O(N)$ |
