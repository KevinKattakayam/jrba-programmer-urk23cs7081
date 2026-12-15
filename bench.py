import random
import time

from algorithms import binary_search


# AI-assisted (ChatGPT), checked by me.
def main():
    random.seed(42)

    print(f"{'n':>10} {'List (ms)':>15} {'Binary (ms)':>15} {'Set (ms)':>15}")
    print("-" * 58)

    for n in [1000, 10000, 100000, 1000000]:
        items = list(range(n))
        item_set = set(items)
        targets = [random.randrange(n) for _ in range(500)]

        start = time.perf_counter()
        for target in targets:
            target in items
        list_time = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        for target in targets:
            binary_search(items, target)
        binary_time = (time.perf_counter() - start) * 1000

        start = time.perf_counter()
        for target in targets:
            target in item_set
        set_time = (time.perf_counter() - start) * 1000

        print(f"{n:>10,} {list_time:>15.4f} {binary_time:>15.4f} {set_time:>15.4f}")


if __name__ == "__main__":
    main()
