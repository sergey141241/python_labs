import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    """n раз list.pop(0) против n раз deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """n раз list.insert(0, x) против n раз head = ll_prepend(head, x)."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    def run_ll():
        head = None
        for x in range(n):
            head = ll_prepend(head, x)

    t_ll = timeit.timeit(run_ll, number=1)
    return t_list, t_ll


def main():
    rows = []
    for n in (10_000, 100_000):
        t_list, t_dq = bench_queue(n)
        rows.append(("queue pop(0) / popleft", n, t_list, t_dq))
    for n in (10_000, 100_000):
        t_list, t_ll = bench_prepend(n)
        rows.append(("insert(0) / ll_prepend", n, t_list, t_ll))

    rows = [(op, n, f"{a:.6f}", f"{b:.6f}", f"{a / b:.1f}") for op, n, a, b in rows]

    print(f"{'операция':<24} {'n':>7}  {'list, с':>10}  {'deque/ll, с':>11}  {'раз':>6}")
    print("-" * 66)
    for op, n, a, b, k in rows:
        print(f"{op:<24} {n:>7}  {a:>10}  {b:>11}  {k:>6}")

    write_csv(rows, "data/lab10/bench.csv", header=("operation", "n", "list", "deque_or_ll", "ratio"))
    print("\nСохранено в data/lab10/bench.csv")


if __name__ == "__main__":
    main()
