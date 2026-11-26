"""
Empirical Benchmarking Engine for Order Statistics in a Live Scoreboard.

Measures actual runtime in milliseconds using high-resolution time.perf_counter().
Supports dataset sizes: 1,000, 5,000, 10,000, 50,000, 100,000.
Evaluates:
- k-th Smallest Query Runtime
- Rank Query Runtime
- Update Runtime
- Multi-iteration average for statistical stability
"""

import time
import statistics
from typing import Dict, Any, List
from .algorithms import (
    RepeatedSortingScoreboard,
    MinHeapScoreboard,
    FenwickScoreboard,
    OrderStatisticScoreboard,
)
from .dataset_generator import generate_random_scores

class BenchmarkSuite:
    def __init__(self, seed: int = 42):
        self.seed = seed

    def run_benchmark_for_size(self, size: int, iterations: int = 3, query_k_count: int = 10, rank_query_count: int = 10) -> Dict[str, Any]:
        """
        Runs comprehensive benchmark for a given dataset size across all algorithms.
        """
        # Generate base dataset
        scores = generate_random_scores(size, min_val=1, max_val=size // 2, seed=self.seed)

        # Test query targets: k values at 1, n//4, n//2, 3n//4, n, etc.
        k_values = [1, max(1, size // 4), max(1, size // 2), max(1, 3 * size // 4), size]
        
        # Test target scores for rank queries
        test_scores = [min(scores), scores[size // 4], scores[size // 2], max(scores), max(scores) + 10]

        algorithms = {
            "Repeated Sorting": lambda: RepeatedSortingScoreboard(scores),
            "Min Heap": lambda: MinHeapScoreboard(scores),
            "Fenwick Tree": lambda: FenwickScoreboard(scores),
            "Order-Statistic Tree": lambda: OrderStatisticScoreboard(scores),
        }

        results = {
            "dataset_size": size,
            "iterations": iterations,
            "algorithms": {}
        }

        for algo_name, constructor in algorithms.items():
            kth_times = []
            rank_times = []
            update_times = []

            for it in range(iterations):
                instance = constructor()

                # 1. Benchmark k-th smallest queries
                t0 = time.perf_counter()
                for k in k_values:
                    _ = instance.find_kth_smallest(k)
                t1 = time.perf_counter()
                # Average time per k-th query in milliseconds
                kth_avg_ms = ((t1 - t0) / len(k_values)) * 1000.0
                kth_times.append(kth_avg_ms)

                # 2. Benchmark Rank queries
                t0 = time.perf_counter()
                for target in test_scores:
                    _ = instance.find_rank(target)
                t1 = time.perf_counter()
                rank_avg_ms = ((t1 - t0) / len(test_scores)) * 1000.0
                rank_times.append(rank_avg_ms)

                # 3. Benchmark Score Updates
                # Pick a sample score to update
                old_val = scores[size // 2]
                new_val = old_val + 5
                t0 = time.perf_counter()
                instance.update_score(old_val, new_val)
                t1 = time.perf_counter()
                update_ms = (t1 - t0) * 1000.0
                update_times.append(update_ms)

            results["algorithms"][algo_name] = {
                "kth_smallest_avg_ms": round(statistics.mean(kth_times), 4),
                "kth_smallest_min_ms": round(min(kth_times), 4),
                "kth_smallest_max_ms": round(max(kth_times), 4),
                "rank_query_avg_ms": round(statistics.mean(rank_times), 4),
                "rank_query_min_ms": round(min(rank_times), 4),
                "rank_query_max_ms": round(max(rank_times), 4),
                "update_avg_ms": round(statistics.mean(update_times), 4),
            }

        return results

    def run_full_suite(self, sizes: List[int] = None, iterations: int = 3) -> List[Dict[str, Any]]:
        """
        Runs suite across the required case study sizes:
        1,000, 5,000, 10,000, 50,000, 100,000.
        """
        if sizes is None:
            sizes = [1000, 5000, 10000, 50000, 100000]

        suite_results = []
        for s in sizes:
            res = self.run_benchmark_for_size(s, iterations=iterations)
            suite_results.append(res)
        return suite_results
