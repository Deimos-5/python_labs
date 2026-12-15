import timeit
import csv
from collections import deque
from src.lab10.linked_list import ll_prepend

def measure(func, n):
    return round(timeit.timeit(func, number=n), 6)

def bench_list_pop0(n):
    lst = list(range(n))
    for _ in range(n):
        lst.pop(0)

def bench_deque_popleft(n):
    q = deque(range(n))
    for _ in range(n):
        q.popleft()

def bench_list_insert0(n):
    lst = list(range(n))
    for _ in range(n):
        lst.insert(0, 0)

def bench_ll_prepend(n):
    head = None
    for i in range(n):
        head = ll_prepend(head, i)

def main():
    results = []
    for n in [10000, 100000]:
        results.append(("list_pop(0)", n, measure(lambda: bench_list_pop0(n), 1)))
        results.append(("deque_popleft", n, measure(lambda: bench_deque_popleft(n), 1)))
        results.append(("list_insert(0)", n, measure(lambda: bench_list_insert0(n), 1)))
        results.append(("ll_prepend", n, measure(lambda: bench_ll_prepend(n), 1)))

    for name, n, t in results:
        print(name, n, t)

    with open("data/lab10/bench.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["operation", "n", "seconds"])
        for row in results:
            writer.writerow(row)

if __name__ == "__main__":
    main()