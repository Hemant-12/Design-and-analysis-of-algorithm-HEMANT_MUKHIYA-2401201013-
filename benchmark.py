import time
import tracemalloc
import random

from sorting_algorithms import (
    bubble_sort, selection_sort, insertion_sort,
    merge_sort, quick_sort, heap_sort
)

algorithms = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort
}

input_sizes = [100, 500, 1000]
random.seed(42)

print("Algorithm                 Size  Condition        Time(ms)  Peak Memory(KB)")

for n in input_sizes:
    data_sets = {
        "Sorted": list(range(n)),
        "Reverse-Sorted": list(range(n, 0, -1)),
        "Random": [random.randint(0, 100000) for _ in range(n)]
    }

    for name, func in algorithms.items():
        for condition, data in data_sets.items():
            times = []
            memories = []

            for _ in range(3):
                tracemalloc.start()
                start = time.perf_counter()
                func(data)
                elapsed = (time.perf_counter() - start) * 1000
                _, peak = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                times.append(elapsed)
                memories.append(peak / 1024)

            print(
                f"{name:24} {n:4}  {condition:15} "
                f"{sum(times)/3:9.4f}  {max(memories):15.2f}"
            )
