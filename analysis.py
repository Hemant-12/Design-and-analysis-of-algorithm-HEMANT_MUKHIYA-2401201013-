import time
import tracemalloc
import random
import matplotlib.pyplot as plt

from sorting_algorithms import (
    bubble_sort, selection_sort, insertion_sort,
    merge_sort, quick_sort, heap_sort
)

from fibonacci_algorithms import (
    fibonacci_recursive, fibonacci_iterative, fibonacci_dynamic
)

sorting_algorithms = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort
}

fibonacci_algorithms = {
    "Recursive": fibonacci_recursive,
    "Iterative": fibonacci_iterative,
    "Dynamic Programming": fibonacci_dynamic
}

# -------------------------------
# Sorting: execution time + memory
# -------------------------------
input_sizes = [100, 500, 1000]
random.seed(42)

sorting_times = {name: [] for name in sorting_algorithms}
sorting_memory = {name: [] for name in sorting_algorithms}

for n in input_sizes:
    data = [random.randint(0, 100000) for _ in range(n)]

    for name, algorithm in sorting_algorithms.items():
        tracemalloc.start()
        start = time.perf_counter()
        algorithm(data)
        elapsed = (time.perf_counter() - start) * 1000
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        sorting_times[name].append(elapsed)
        sorting_memory[name].append(peak / 1024)

plt.figure()
for name in sorting_algorithms:
    plt.plot(input_sizes, sorting_times[name], marker="o", label=name)
plt.xlabel("Input Size")
plt.ylabel("Execution Time (ms)")
plt.title("Sorting Execution Time - Random Data")
plt.legend()
plt.grid(True)
plt.savefig("sorting_execution_time.png")
plt.show()

plt.figure()
for name in sorting_algorithms:
    plt.plot(input_sizes, sorting_memory[name], marker="o", label=name)
plt.xlabel("Input Size")
plt.ylabel("Peak Memory (KB)")
plt.title("Sorting Memory Consumption")
plt.legend()
plt.grid(True)
plt.savefig("sorting_memory_consumption.png")
plt.show()

# ------------------------------------
# Sorting: input-condition comparison
# ------------------------------------
condition_times = {name: [] for name in sorting_algorithms}
n = 1000
data_sets = {
    "Sorted": list(range(n)),
    "Reverse-Sorted": list(range(n, 0, -1)),
    "Random": [random.randint(0, 100000) for _ in range(n)]
}

for name, algorithm in sorting_algorithms.items():
    for condition, data in data_sets.items():
        start = time.perf_counter()
        algorithm(data)
        elapsed = (time.perf_counter() - start) * 1000
        condition_times[name].append(elapsed)

plt.figure()
conditions = list(data_sets.keys())
for name in sorting_algorithms:
    plt.plot(conditions, condition_times[name], marker="o", label=name)
plt.xlabel("Input Condition")
plt.ylabel("Execution Time (ms)")
plt.title("Sorting Time by Input Condition (n=1000)")
plt.legend()
plt.grid(True)
plt.savefig("sorting_condition_time.png")
plt.show()

# -------------------------------
# Fibonacci: execution time
# -------------------------------
fib_sizes = [10, 20, 25, 30, 32]
fib_times = {name: [] for name in fibonacci_algorithms}

for n in fib_sizes:
    for name, algorithm in fibonacci_algorithms.items():
        start = time.perf_counter()
        algorithm(n)
        elapsed = (time.perf_counter() - start) * 1000
        fib_times[name].append(elapsed)

plt.figure()
for name in fibonacci_algorithms:
    plt.plot(fib_sizes, fib_times[name], marker="o", label=name)
plt.xlabel("Fibonacci n")
plt.ylabel("Execution Time (ms)")
plt.title("Fibonacci Execution Time")
plt.legend()
plt.grid(True)
plt.savefig("fibonacci_execution_time.png")
plt.show()

# -------------------------------
# Fibonacci: memory consumption
# -------------------------------
fib_memory = {name: [] for name in fibonacci_algorithms}

for n in fib_sizes:
    for name, algorithm in fibonacci_algorithms.items():
        tracemalloc.start()
        algorithm(n)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        fib_memory[name].append(peak / 1024)

plt.figure()
for name in fibonacci_algorithms:
    plt.plot(fib_sizes, fib_memory[name], marker="o", label=name)
plt.xlabel("Fibonacci n")
plt.ylabel("Peak Memory (KB)")
plt.title("Fibonacci Memory Consumption")
plt.legend()
plt.grid(True)
plt.savefig("fibonacci_memory_consumption.png")
plt.show()
