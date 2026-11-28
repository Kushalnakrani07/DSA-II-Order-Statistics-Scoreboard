"""
Augmented Order-Statistic AVL Tree (Self-Balancing BST) from Scratch.

Academic Topic Focus:
- Topic: "Order-Statistic Trees & Alternatives"
- This data structure is the theoretical gold standard that Fenwick Trees and Heaps
  are compared against.
- Each node maintains:
  - `score`: the key
  - `count`: number of duplicate players holding this exact score
  - `size`: total elements in subtree (sum of counts in left subtree, right subtree, and self)
  - `height`: height for AVL balancing
- Operations:
  - Insert: O(log N)
  - Delete: O(log N)
  - Find k-th smallest: O(log N) using subtree sizes
  - Find rank: O(log N) using subtree sizes
- Advantage over Fenwick + Coordinate Compression:
  - Truly dynamic! No pre-known universe needed; accepts any continuous or unknown scores
    without rebuilding!
"""

from __future__ import annotations

class OSTNode:
    __slots__ = ('score', 'count', 'size', 'height', 'left', 'right')

    def __init__(self, score: float | int):
        self.score = score
        self.count = 1
        self.size = 1
        self.height = 1
        self.left = None
        self.right = None

class OrderStatisticTree:
    """
    Self-balancing AVL tree augmented with subtree size and frequency counts.
    """
    def __init__(self):
        self.root = None

    def _node_size(self, node: OSTNode | None) -> int:
        return node.size if node else 0

    def _node_height(self, node: OSTNode | None) -> int:
        return node.height if node else 0

    def _update(self, node: OSTNode) -> None:
        node.height = 1 + max(self._node_height(node.left), self._node_height(node.right))
        node.size = node.count + self._node_size(node.left) + self._node_size(node.right)

    def _balance_factor(self, node: OSTNode) -> int:
        return self._node_height(node.left) - self._node_height(node.right)

    def _rotate_right(self, y: OSTNode) -> OSTNode:
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self._update(y)
        self._update(x)
        return x

    def _rotate_left(self, x: OSTNode) -> OSTNode:
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self._update(x)
        self._update(y)
        return y

    def _rebalance(self, node: OSTNode) -> OSTNode:
        self._update(node)
        bf = self._balance_factor(node)

        # Left heavy
        if bf > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Right heavy
        if bf < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def insert(self, score: float | int) -> None:
        self.root = self._insert(self.root, score)

    def _insert(self, node: OSTNode | None, score: float | int) -> OSTNode:
        if not node:
            return OSTNode(score)

        if score == node.score:
            node.count += 1
            node.size += 1
            return node
        elif score < node.score:
            node.left = self._insert(node.left, score)
        else:
            node.right = self._insert(node.right, score)

        return self._rebalance(node)

    def delete(self, score: float | int) -> bool:
        """Deletes one occurrence of score. Returns True if found & removed."""
        found = [False]
        self.root = self._delete(self.root, score, found)
        return found[0]

    def _delete(self, node: OSTNode | None, score: float | int, found: list[bool]) -> OSTNode | None:
        if not node:
            return None

        if score < node.score:
            node.left = self._delete(node.left, score, found)
        elif score > node.score:
            node.right = self._delete(node.right, score, found)
        else:
            found[0] = True
            if node.count > 1:
                node.count -= 1
                node.size -= 1
                return node
            else:
                if not node.left:
                    return node.right
                elif not node.right:
                    return node.left
                else:
                    # In-order successor (min of right subtree)
                    succ = node.right
                    while succ.left:
                        succ = succ.left
                    node.score = succ.score
                    node.count = succ.count
                    # Delete the successor node entirely
                    node.right = self._delete_all_of_node(node.right, succ.score)

        return self._rebalance(node)

    def _delete_all_of_node(self, node: OSTNode | None, score: float | int) -> OSTNode | None:
        if not node:
            return None
        if score < node.score:
            node.left = self._delete_all_of_node(node.left, score)
        elif score > node.score:
            node.right = self._delete_all_of_node(node.right, score)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left
            succ = node.right
            while succ.left:
                succ = succ.left
            node.score = succ.score
            node.count = succ.count
            node.right = self._delete_all_of_node(node.right, succ.score)
        return self._rebalance(node)

    def size(self) -> int:
        return self._node_size(self.root)

    def find_kth_smallest(self, k: int) -> float | int:
        """
        Finds k-th smallest element in O(log N) time.
        """
        n = self.size()
        if n == 0:
            raise ValueError("Cannot query k-th smallest score from an empty tree.")
        if k < 1 or k > n:
            raise IndexError(f"Invalid k={k}. Must be between 1 and {n}.")

        curr = self.root
        while curr:
            left_size = self._node_size(curr.left)
            if k <= left_size:
                curr = curr.left
            elif k <= left_size + curr.count:
                return curr.score
            else:
                k -= (left_size + curr.count)
                curr = curr.right
        raise RuntimeError("k-th smallest traversal failed.")

    def find_rank(self, target_score: float | int) -> int:
        """
        Finds rank of target_score: (Count of elements strictly smaller) + 1.
        Time Complexity: O(log N).
        """
        if self.size() == 0:
            raise ValueError("Cannot query rank from an empty tree.")

        strictly_smaller = 0
        curr = self.root
        while curr:
            if target_score == curr.score:
                strictly_smaller += self._node_size(curr.left)
                break
            elif target_score < curr.score:
                curr = curr.left
            else:
                strictly_smaller += self._node_size(curr.left) + curr.count
                curr = curr.right
        return strictly_smaller + 1


class OrderStatisticScoreboard:
    """Scoreboard wrapper around Augmented OST."""
    def __init__(self, initial_scores=None):
        self.tree = OrderStatisticTree()
        if initial_scores:
            for s in initial_scores:
                self.tree.insert(s)

    def add_score(self, score: float | int) -> None:
        self.tree.insert(score)

    def remove_score(self, score: float | int) -> bool:
        return self.tree.delete(score)

    def update_score(self, old_score: float | int, new_score: float | int) -> bool:
        if self.remove_score(old_score):
            self.add_score(new_score)
            return True
        return False

    def size(self) -> int:
        return self.tree.size()

    def find_kth_smallest(self, k: int) -> float | int:
        return self.tree.find_kth_smallest(k)

    def find_rank(self, target_score: float | int) -> int:
        return self.tree.find_rank(target_score)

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

