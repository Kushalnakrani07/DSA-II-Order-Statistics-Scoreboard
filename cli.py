"""
Interactive Terminal CLI for Order Statistics Live Scoreboard.
Ideal for viva demonstration, automated checking, and quick terminal queries.
"""

import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from src.scoreboard import ScoreboardManager
from src.benchmark import BenchmarkSuite

def print_banner():
    print("""
========================================================================
     ORDER STATISTICS IN A LIVE SCOREBOARD | DSA II MINI PROJECT
                      ITM SKILLS UNIVERSITY
========================================================================
""")

def display_menu():
    print("\n[ MENU ]")
    print(" 1. View Live Scoreboard Table (with computed ranks)")
    print(" 2. Add New Player")
    print(" 3. Update Player Score")
    print(" 4. Delete Player")
    print(" 5. Query k-th Smallest Score (Cross-Algorithm Verification)")
    print(" 6. Query Rank of a Score (Cross-Algorithm Verification)")
    print(" 7. Run Empirical Benchmark (1K, 5K, 10K, 50K elements)")
    print(" 8. Run Automated Test Suite (All 10 Edge Cases)")
    print(" 9. Reset Scoreboard (Default / Case Study Example)")
    print(" 0. Exit")

def main():
    print_banner()
    initial_players = [
        {"id": "P01", "name": "Aarav Sharma", "score": 10},
        {"id": "P02", "name": "Priya Patel", "score": 20},
        {"id": "P03", "name": "Carlos Gomez", "score": 20},
        {"id": "P04", "name": "Emma Watson", "score": 30},
        {"id": "P05", "name": "David Miller", "score": 40},
    ]
    manager = ScoreboardManager(initial_players)

    while True:
        display_menu()
        choice = input("\nEnter choice [0-9]: ").strip()

        if choice == "1":
            table = manager.get_scoreboard_table()
            print("\n" + "=" * 55)
            print(f"{'Player ID':<12} {'Player Name':<20} {'Score':<10} {'Rank':<8}")
            print("-" * 55)
            for row in table:
                print(f"{row['id']:<12} {row['name']:<20} {row['score']:<10} {row['rank']:<8}")
            print("=" * 55)
            stats = manager.get_statistics_summary()
            print(f"Total: {stats['total_players']} | Min: {stats['lowest_score']} | Max: {stats['highest_score']} | Avg: {stats['average_score']}")

        elif choice == "2":
            pid = input("Enter Player ID (e.g. P11): ").strip()
            name = input("Enter Player Name: ").strip()
            try:
                score = float(input("Enter Score: ").strip())
                manager.add_player(pid, name, score)
                print(f"✓ Player '{name}' added with score {score}.")
            except Exception as e:
                print(f"✗ Error: {e}")

        elif choice == "3":
            pid = input("Enter Player ID to update: ").strip()
            try:
                new_score = float(input("Enter New Score: ").strip())
                manager.update_player_score(pid, new_score)
                print(f"✓ Player {pid} score updated to {new_score}.")
            except Exception as e:
                print(f"✗ Error: {e}")

        elif choice == "4":
            pid = input("Enter Player ID to delete: ").strip()
            try:
                p = manager.delete_player(pid)
                print(f"✓ Player {p['name']} ({pid}) deleted.")
            except Exception as e:
                print(f"✗ Error: {e}")

        elif choice == "5":
            try:
                k = int(input(f"Enter k (1 to {manager.get_player_count()}): ").strip())
                res = manager.query_kth_smallest(k)
                print(f"\nResult: {k}-th smallest score is -> {res['result']}")
                print("Algorithm Consistency Verification:")
                for algo, val in res["algorithm_results"].items():
                    print(f"  • {algo:<22}: {val}")
                print(f"  Status: {'✓ 100% Consistent Across All Engines' if res['is_consistent'] else '✗ Discrepancy Found'}")
            except Exception as e:
                print(f"✗ Error: {e}")

        elif choice == "6":
            try:
                score = float(input("Enter score to find rank: ").strip())
                res = manager.query_rank(score)
                print(f"\nResult: Rank of score {score} is -> {res['rank']}")
                print("Formula applied: (Scores strictly smaller than target) + 1")
                print("Algorithm Verification:")
                for algo, val in res["algorithm_results"].items():
                    print(f"  • {algo:<22}: Rank {val}")
            except Exception as e:
                print(f"✗ Error: {e}")

        elif choice == "7":
            print("\nRunning Empirical Benchmarks...")
            print("Target sizes: 1,000, 5,000, 10,000, 50,000 elements")
            suite = BenchmarkSuite(seed=42)
            results = suite.run_full_suite(sizes=[1000, 5000, 10000, 50000], iterations=2)
            for r in results:
                print(f"\n--- Dataset Size: {r['dataset_size']:,} elements ---")
                print(f"{'Algorithm':<22} {'k-th Query (ms)':<18} {'Rank Query (ms)':<18} {'Update (ms)':<15}")
                print("-" * 75)
                for algo, data in r["algorithms"].items():
                    print(f"{algo:<22} {data['kth_smallest_avg_ms']:<18.4f} {data['rank_query_avg_ms']:<18.4f} {data['update_avg_ms']:<15.4f}")

        elif choice == "8":
            print("\nRunning automated tests...")
            os.system(f"python3 -m unittest discover -s {os.path.join(current_dir, 'tests')} -p 'test_*.py'")

        elif choice == "9":
            manager = ScoreboardManager(initial_players)
            print("✓ Reset scoreboard to default Case Study dataset [10, 20, 20, 30, 40].")

        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please select 0-9.")

if __name__ == "__main__":
    main()
