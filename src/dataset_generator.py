"""
Dataset Generator for Reproducible Benchmarking and Testing.
"""

import random
from typing import List, Dict

def generate_random_scores(size: int, min_val: int = 1, max_val: int = 1000, seed: int = 42) -> List[int]:
    """
    Generates a deterministic list of integer scores for reproducibility.
    Includes duplicates based on range density.
    """
    rng = random.Random(seed)
    return [rng.randint(min_val, max_val) for _ in range(size)]

def generate_player_dataset(size: int, seed: int = 42) -> List[Dict[str, any]]:
    """
    Generates a complete player dataset with IDs, names, and scores.
    """
    rng = random.Random(seed)
    first_names = ["Alex", "Aarav", "Priya", "Carlos", "Emma", "David", "Zara", "Vikram", "Sophia", "Liam"]
    last_names = ["Sharma", "Patel", "Smith", "Zhang", "Garcia", "Johnson", "Mehta", "Khan", "Gupta", "Lee"]

    dataset = []
    for i in range(1, size + 1):
        fn = rng.choice(first_names)
        ln = rng.choice(last_names)
        dataset.append({
            "id": f"P{i:05d}",
            "name": f"{fn} {ln}",
            "score": rng.randint(10, 10000)
        })
    return dataset

def generate_adversarial_dataset(size: int, mode: str = "all_duplicates") -> List[int]:
    """
    Generates adversarial edge cases:
    - 'all_duplicates': all scores identical
    - 'sorted_asc': strictly sorted ascending
    - 'sorted_desc': strictly sorted descending
    - 'two_clusters': clustered at extremes
    """
    if mode == "all_duplicates":
        return [500] * size
    elif mode == "sorted_asc":
        return list(range(1, size + 1))
    elif mode == "sorted_desc":
        return list(range(size, 0, -1))
    elif mode == "two_clusters":
        half = size // 2
        return [10] * half + [9999] * (size - half)
    else:
        return generate_random_scores(size)
