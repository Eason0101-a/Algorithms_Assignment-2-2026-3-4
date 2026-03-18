from __future__ import annotations

import random
import statistics
import time
from dataclasses import dataclass
from typing import Callable, Dict, List


@dataclass
class BenchmarkResult:
    name: str
    times_by_size: Dict[int, float]


def insertion_sort(arr: List[int]) -> None:
    """In-place insertion sort."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def bubble_sort(arr: List[int]) -> None:
    """In-place bubble sort with early-stop optimization."""
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break


def _partition(arr: List[int], low: int, high: int) -> int:
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def _quick_sort(arr: List[int], low: int, high: int) -> None:
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort(arr, low, pi - 1)
        _quick_sort(arr, pi + 1, high)


def quick_sort(arr: List[int]) -> None:
    """In-place quick sort (Lomuto partition)."""
    if len(arr) <= 1:
        return
    _quick_sort(arr, 0, len(arr) - 1)


def benchmark_algorithm(
    name: str,
    sort_fn: Callable[[List[int]], None],
    sizes: List[int],
    trials: int,
    rng_seed: int,
) -> BenchmarkResult:
    rng = random.Random(rng_seed)
    times_by_size: Dict[int, float] = {}

    for n in sizes:
        trial_times: List[float] = []
        for _ in range(trials):
            arr = [rng.randint(-1_000_000, 1_000_000) for _ in range(n)]
            expected = sorted(arr)

            start = time.perf_counter()
            sort_fn(arr)
            elapsed = time.perf_counter() - start

            if arr != expected:
                raise ValueError(f"{name} failed correctness check for n={n}")
            trial_times.append(elapsed)

        times_by_size[n] = statistics.median(trial_times)

    return BenchmarkResult(name=name, times_by_size=times_by_size)


def doubling_ratios(times_by_size: Dict[int, float]) -> Dict[int, float]:
    ratios: Dict[int, float] = {}
    sizes = sorted(times_by_size.keys())
    for i in range(len(sizes) - 1):
        n1, n2 = sizes[i], sizes[i + 1]
        if n2 == 2 * n1 and times_by_size[n1] > 0:
            ratios[n2] = times_by_size[n2] / times_by_size[n1]
    return ratios


def print_results(results: List[BenchmarkResult], sizes: List[int]) -> None:
    print("=== Assignment 2: Insertion Sort, Bubble Sort, Quick Sort ===")
    print("Empirical Observation of Time Complexity")
    print()

    header = ["Algorithm"] + [f"n={n}" for n in sizes]
    width = 14
    print("".join(col.ljust(width) for col in header))
    print("-" * (width * len(header)))

    for r in results:
        row = [r.name] + [f"{r.times_by_size[n]:.6f}s" for n in sizes]
        print("".join(col.ljust(width) for col in row))

    print("\n=== Doubling Ratios t(2n)/t(n) ===")
    for r in results:
        ratios = doubling_ratios(r.times_by_size)
        ratio_text = ", ".join(f"{n//2}->{n}: {ratio:.2f}" for n, ratio in ratios.items())
        print(f"{r.name:14}{ratio_text}")


def main() -> None:
    sizes = [200, 400, 800, 1600, 3200]
    trials = 5

    algorithms = [
        ("InsertionSort", insertion_sort, 2026031801),
        ("BubbleSort", bubble_sort, 2026031802),
        ("QuickSort", quick_sort, 2026031803),
    ]

    results: List[BenchmarkResult] = []
    for name, fn, seed in algorithms:
        result = benchmark_algorithm(name, fn, sizes, trials, seed)
        results.append(result)

    print_results(results, sizes)


if __name__ == "__main__":
    main()
