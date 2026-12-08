import csv
import time

from .generators import (
    nearly_sorted_numbers,
    random_numbers,
    repeated_numbers,
    sorted_numbers,
    sorted_reversed_numbers,
)
from .sorts import insertion_sort, merge_sort


def sort_times(sort_function, items: list[int]) -> float:
    """Измерение времени одного запуска определенной сортировки."""

    numbers = items.copy()

    start = time.perf_counter()
    sort_function(numbers)
    epsilon = time.perf_counter() - start

    return epsilon


def run_benchmark(
    size_lst_tz: list[int], repeats_tz: int = 5, seed: int = 52526767
) -> list[dict]:
    """Измерить время сортировок на разных данных."""

    sorts = {
        "insertion": insertion_sort,
        "merge": merge_sort,
    }

    generators = {
        "random": random_numbers,
        "sorted": sorted_numbers,
        "reversed": sorted_reversed_numbers,
        "nearly_sorted": nearly_sorted_numbers,
        "repeated": repeated_numbers,
    }

    results: list[dict] = []
    for size in size_lst_tz:
        for data_type, generator in generators.items():
            numbers = generator(size, seed)

            for algorithm, sort_function in sorts.items():
                for repeat in range(1, repeats_tz + 1):
                    seconds = sort_times(sort_function, numbers)

                    results.append(
                        {
                            "algorithm": algorithm,
                            "data_type": data_type,
                            "size": size,
                            "repeat": repeat,
                            "seconds": seconds,
                        }
                    )

    return results


def save_results(path: str, results: list[dict]) -> None:
    """Сохранить результаты замеров в CSV."""

    fields = ["algorithm", "data_type", "size", "repeat", "seconds"]

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
