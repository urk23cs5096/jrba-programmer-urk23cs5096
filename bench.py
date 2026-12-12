# AI-assisted (ChatGPT), checked by me.

import random
import time

from algorithms import binary_search


def benchmark(search_function, numbers, lookups):
    """Measure the time taken for 500 search operations."""

    start = time.perf_counter()

    for value in lookups:
        search_function(value)

    end = time.perf_counter()

    return end - start


def main():
    sizes = [1000, 10000, 100000, 1000000]

    print(
        f"{'n':<12}"
        f"{'x in list (s)':<20}"
        f"{'binary_search (s)':<22}"
        f"{'x in set (s)':<15}"
    )

    for n in sizes:

        numbers = list(range(n))
        number_set = set(numbers)

        lookups = [
            random.randrange(n)
            for _ in range(500)
        ]

        list_time = benchmark(
            lambda x: x in numbers,
            numbers,
            lookups
        )

        binary_time = benchmark(
            lambda x: binary_search(numbers, x),
            numbers,
            lookups
        )

        set_time = benchmark(
            lambda x: x in number_set,
            number_set,
            lookups
        )

        print(
            f"{n:<12}"
            f"{list_time:<20.6f}"
            f"{binary_time:<22.6f}"
            f"{set_time:<15.6f}"
        )


if __name__ == "__main__":
    main()