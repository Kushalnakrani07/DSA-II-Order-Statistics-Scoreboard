"""
Scoreboard Manager coordinating players, scores, and order-statistic queries.
Maintains player records and synchronizes with underlying algorithm implementations.
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional
from .algorithms import (
    RepeatedSortingScoreboard,
    MinHeapScoreboard,
    FenwickScoreboard,
    OrderStatisticScoreboard,
)

class ScoreboardManager:
    """
    Manages live player records and supports query dispatch across multiple
    underlying order-statistic data structure implementations.
    """
    def __init__(self, initial_players: Optional[List[Dict[str, Any]]] = None):
        # player_id -> {'id': str, 'name': str, 'score': float}
        self.players: Dict[str, Dict[str, Any]] = {}
        
        # Instantiate all algorithm instances
        self.algo_repeated_sorting = RepeatedSortingScoreboard()
        self.algo_min_heap = MinHeapScoreboard()
        self.algo_fenwick = FenwickScoreboard()
        self.algo_ost = OrderStatisticScoreboard()

        if initial_players:
            for p in initial_players:
                self.add_player(p["id"], p["name"], p["score"])

    def add_player(self, player_id: str, name: str, score: float | int) -> Dict[str, Any]:
        """
        Adds a new player with a unique ID.
        Raises ValueError if player_id already exists.
        """
        if player_id in self.players:
            raise ValueError(f"Player ID '{player_id}' already exists.")

        player = {"id": player_id, "name": name, "score": score}
        self.players[player_id] = player

        # Sync with all algorithm engines
        self.algo_repeated_sorting.add_score(score)
        self.algo_min_heap.add_score(score)
        self.algo_fenwick.add_score(score)
        self.algo_ost.add_score(score)

        return player

    def update_player_score(self, player_id: str, new_score: float | int) -> Dict[str, Any]:
        """
        Updates an existing player's score.
        Removes the old score and inserts the new score in all data structures.
        """
        if player_id not in self.players:
            raise KeyError(f"Player ID '{player_id}' not found.")

        old_score = self.players[player_id]["score"]
        self.players[player_id]["score"] = new_score

        # Sync updates across engines
        self.algo_repeated_sorting.update_score(old_score, new_score)
        self.algo_min_heap.update_score(old_score, new_score)
        self.algo_fenwick.update_score(old_score, new_score)
        self.algo_ost.update_score(old_score, new_score)

        return self.players[player_id]

    def delete_player(self, player_id: str) -> Dict[str, Any]:
        """
        Deletes a player by ID.
        Removes their score from all engines.
        """
        if player_id not in self.players:
            raise KeyError(f"Player ID '{player_id}' not found.")

        player = self.players.pop(player_id)
        score = player["score"]

        self.algo_repeated_sorting.remove_score(score)
        self.algo_min_heap.remove_score(score)
        self.algo_fenwick.remove_score(score)
        self.algo_ost.remove_score(score)

        return player

    def get_player_count(self) -> int:
        return len(self.players)

    def get_all_scores(self) -> List[float | int]:
        return [p["score"] for p in self.players.values()]

    def get_scoreboard_table(self, descending: bool = False) -> List[Dict[str, Any]]:
        """
        Returns full list of players with their calculated ranks.
        Rank definition: (Count of scores strictly smaller) + 1.
        By default, sorted ascending by score (order-statistics view).
        Set descending=True for traditional high-score leaderboard view.
        """
        if not self.players:
            return []

        # Calculate ranks using RepeatedSorting baseline (canonical)
        table = []
        for p in self.players.values():
            rank = self.algo_repeated_sorting.find_rank(p["score"])
            table.append({
                "id": p["id"],
                "name": p["name"],
                "score": p["score"],
                "rank": rank
            })

        table.sort(key=lambda x: (x["score"], x["name"]), reverse=descending)
        return table

    def get_statistics_summary(self) -> Dict[str, Any]:
        """
        Computes dashboard KPIs: total players, highest, lowest, average score.
        """
        scores = self.get_all_scores()
        if not scores:
            return {
                "total_players": 0,
                "highest_score": None,
                "lowest_score": None,
                "average_score": 0.0,
            }
        return {
            "total_players": len(scores),
            "highest_score": max(scores),
            "lowest_score": min(scores),
            "average_score": round(sum(scores) / len(scores), 2),
        }

    def query_kth_smallest(self, k: int, algorithm: str = "all") -> Dict[str, Any]:
        """
        Queries the k-th smallest score using selected algorithm or all algorithms
        to verify cross-consistency.
        Supports aliases: 'ost', 'heap', 'fenwick', 'sorting', 'all'.
        """
        algo = algorithm.lower().strip()
        results = {}
        if algo in ("repeated_sorting", "sorting", "sort", "all"):
            results["repeated_sorting"] = self.algo_repeated_sorting.find_kth_smallest(k)
        if algo in ("min_heap", "heap", "all"):
            results["min_heap"] = self.algo_min_heap.find_kth_smallest(k)
        if algo in ("fenwick", "fenwick_tree", "bit", "all"):
            results["fenwick"] = self.algo_fenwick.find_kth_smallest(k)
        if algo in ("order_statistic_tree", "ost", "avl", "tree", "all"):
            results["order_statistic_tree"] = self.algo_ost.find_kth_smallest(k)

        if not results:
            raise ValueError(f"Unknown algorithm: '{algorithm}'. Choose from: 'all', 'repeated_sorting', 'min_heap', 'fenwick', 'order_statistic_tree'.")

        values = list(results.values())
        is_consistent = all(v == values[0] for v in values) if values else True

        return {
            "k": k,
            "result": values[0] if values else None,
            "algorithm_results": results,
            "is_consistent": is_consistent
        }

    def query_rank(self, score: float | int, algorithm: str = "all") -> Dict[str, Any]:
        """
        Queries the rank of a score using selected algorithm or all algorithms.
        Supports aliases: 'ost', 'heap', 'fenwick', 'sorting', 'all'.
        """
        algo = algorithm.lower().strip()
        results = {}
        if algo in ("repeated_sorting", "sorting", "sort", "all"):
            results["repeated_sorting"] = self.algo_repeated_sorting.find_rank(score)
        if algo in ("min_heap", "heap", "all"):
            results["min_heap"] = self.algo_min_heap.find_rank(score)
        if algo in ("fenwick", "fenwick_tree", "bit", "all"):
            results["fenwick"] = self.algo_fenwick.find_rank(score)
        if algo in ("order_statistic_tree", "ost", "avl", "tree", "all"):
            results["order_statistic_tree"] = self.algo_ost.find_rank(score)

        if not results:
            raise ValueError(f"Unknown algorithm: '{algorithm}'. Choose from: 'all', 'repeated_sorting', 'min_heap', 'fenwick', 'order_statistic_tree'.")

        values = list(results.values())
        is_consistent = all(v == values[0] for v in values) if values else True

        return {
            "score": score,
            "rank": values[0] if values else None,
            "algorithm_results": results,
            "is_consistent": is_consistent
        }
