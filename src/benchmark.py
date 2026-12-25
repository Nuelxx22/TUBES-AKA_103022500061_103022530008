import json
from pathlib import Path
import random
import time

import matplotlib.pyplot as plt

from algorithms import BinarySearch, LinearSearch, PropertySearcher, merge_sort
from data_loader import load_data, sample_data


SIZES = [100, 200, 400, 600, 800, 1000]
REPEATS = 200
AVG_SAMPLES = 30


def measure_time(searcher, houses, target_ids, repeats):
    total_ns = 0
    total_steps = 0
    runs = len(target_ids) * repeats

    for target_id in target_ids:
        for _ in range(repeats):
            result = searcher.search(houses, target_id)
            total_ns += result.time_ns
            total_steps += result.steps

    avg_us = (total_ns / runs) / 1000.0
    avg_steps = total_steps / runs
    return avg_us, avg_steps


def run_benchmark(all_houses, sizes=None):
    test_sizes = sorted(set(sizes)) if sizes else list(SIZES)

    sort_all_start = time.perf_counter_ns()
    _ = merge_sort(all_houses)
    sort_all_ms = (time.perf_counter_ns() - sort_all_start) / 1_000_000.0

    linear = LinearSearch()
    binary = BinarySearch()
    searcher = PropertySearcher(linear)

    rand = random.Random(123)
    rows = []

    for n in test_sizes:
        subset = sample_data(all_houses, n, seed=42)

        sort_start = time.perf_counter_ns()
        sorted_subset = merge_sort(subset)
        sort_ms = (time.perf_counter_ns() - sort_start) / 1_000_000.0

        avg_targets = [rand.choice(subset)["id"] for _ in range(AVG_SAMPLES)]
        worst_target = [-1]

        searcher.set_strategy(linear)
        lin_best_us, lin_best_steps = measure_time(searcher, subset, [subset[0]["id"]], REPEATS)
        lin_avg_us, lin_avg_steps = measure_time(searcher, subset, avg_targets, 50)
        lin_worst_us, lin_worst_steps = measure_time(searcher, subset, worst_target, REPEATS)

        searcher.set_strategy(binary)
        mid = (len(sorted_subset) - 1) // 2
        bin_best_us, bin_best_steps = measure_time(
            searcher, sorted_subset, [sorted_subset[mid]["id"]], REPEATS
        )
        bin_avg_us, bin_avg_steps = measure_time(searcher, sorted_subset, avg_targets, 50)
        bin_worst_us, bin_worst_steps = measure_time(searcher, sorted_subset, worst_target, REPEATS)

        rows.append(
            {
                "n": len(subset),
                "sort_ms": round(sort_ms, 4),
                "linear_best_us": round(lin_best_us, 3),
                "linear_avg_us": round(lin_avg_us, 3),
                "linear_worst_us": round(lin_worst_us, 3),
                "linear_best_steps": round(lin_best_steps, 1),
                "linear_avg_steps": round(lin_avg_steps, 1),
                "linear_worst_steps": round(lin_worst_steps, 1),
                "binary_best_us": round(bin_best_us, 3),
                "binary_avg_us": round(bin_avg_us, 3),
                "binary_worst_us": round(bin_worst_us, 3),
                "binary_best_steps": round(bin_best_steps, 1),
                "binary_avg_steps": round(bin_avg_steps, 1),
                "binary_worst_steps": round(bin_worst_steps, 1),
            }
        )

    return {
        "total_rows": len(all_houses),
        "sort_all_ms": round(sort_all_ms, 2),
        "sizes": [r["n"] for r in rows],
        "results": rows,
    }


def make_chart(benchmark_data):
    ns = [r["n"] for r in benchmark_data["results"]]

    lin_best = [r["linear_best_us"] for r in benchmark_data["results"]]
    lin_avg = [r["linear_avg_us"] for r in benchmark_data["results"]]
    lin_worst = [r["linear_worst_us"] for r in benchmark_data["results"]]

    bin_best = [r["binary_best_us"] for r in benchmark_data["results"]]
    bin_avg = [r["binary_avg_us"] for r in benchmark_data["results"]]
    bin_worst = [r["binary_worst_us"] for r in benchmark_data["results"]]

    lin_avg_steps = [r["linear_avg_steps"] for r in benchmark_data["results"]]
    lin_worst_steps = [r["linear_worst_steps"] for r in benchmark_data["results"]]
    bin_avg_steps = [r["binary_avg_steps"] for r in benchmark_data["results"]]
    bin_worst_steps = [r["binary_worst_steps"] for r in benchmark_data["results"]]

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=160)

    ax1.plot(ns, lin_worst, marker="o", linewidth=2.2, color="tab:red", label="Linear Search - Worst O(n)")
    ax1.plot(ns, lin_avg, marker="s", linewidth=2.0, color="tab:orange", label="Linear Search - Average O(n)")
    ax1.plot(ns, lin_best, marker="^", linewidth=1.8, linestyle="--", color="gold", label="Linear Search - Best O(1)")

    ax1.plot(ns, bin_worst, marker="o", linewidth=2.2, color="navy", label="Binary Search - Worst O(log n)")
    ax1.plot(ns, bin_avg, marker="s", linewidth=2.0, color="tab:blue", label="Binary Search - Average O(log n)")
    ax1.plot(ns, bin_best, marker="^", linewidth=1.8, linestyle="--", color="skyblue", label="Binary Search - Best O(1)")

    ax1.set_title("Perbandingan Waktu Eksekusi (us)", fontsize=12, fontweight="bold", pad=10)
    ax1.set_xlabel("Ukuran Data (n)", fontsize=10)
    ax1.set_ylabel("Waktu Rata-rata (mikrodetik)", fontsize=10)
    ax1.set_xticks(ns)
    ax1.legend(fontsize=8.5, loc="upper left", frameon=True)

    ax2.plot(ns, lin_worst_steps, marker="o", linewidth=2.2, color="tab:red", label="Linear Search - Worst")
    ax2.plot(ns, lin_avg_steps, marker="s", linewidth=2.0, color="tab:orange", label="Linear Search - Average")
    ax2.plot(ns, bin_worst_steps, marker="o", linewidth=2.2, color="navy", label="Binary Search - Worst")
    ax2.plot(ns, bin_avg_steps, marker="s", linewidth=2.0, color="tab:blue", label="Binary Search - Average")

    ax2.set_title("Perbandingan Jumlah Langkah", fontsize=12, fontweight="bold", pad=10)
    ax2.set_xlabel("Ukuran Data (n)", fontsize=10)
    ax2.set_ylabel("Jumlah Perbandingan", fontsize=10)
    ax2.set_xticks(ns)
    ax2.legend(fontsize=8.5, loc="upper left", frameon=True)

    fig.suptitle(
        "Benchmark Linear Search (Iteratif) vs Binary Search (Rekursif) - King County House Pricing",
        fontsize=12.5,
        fontweight="bold",
        y=1.02,
    )
    plt.tight_layout()
    return fig


def save_benchmark(root, sizes=None):
    all_houses = load_data(root / "data" / "house_prices.csv")
    data = run_benchmark(all_houses, sizes)

    ss_dir = root / "screenshots"
    ss_dir.mkdir(parents=True, exist_ok=True)
    with open(ss_dir / "benchmark_results.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    fig = make_chart(data)
    fig.savefig(ss_dir / "benchmark_chart.png", bbox_inches="tight", dpi=160)
    plt.close(fig)
    return data


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    data = save_benchmark(root)
    print(f"Total rows: {data['total_rows']} | Merge Sort all: {data['sort_all_ms']} ms")
    for r in data["results"]:
        print(
            f"n={r['n']:>4} | Linear(us): {r['linear_best_us']:.2f} / {r['linear_avg_us']:.2f} / {r['linear_worst_us']:.2f}"
            f" | Binary(us): {r['binary_best_us']:.2f} / {r['binary_avg_us']:.2f} / {r['binary_worst_us']:.2f}"
        )
