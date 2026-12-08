import csv

from algolab.benchmark import save_results, sort_times


def test_time(numbers) -> None:
    """Замер передаёт сортировке копию списка."""
    old = numbers.copy()

    def sort(items):
        assert items == old
        items.clear()

    for _ in range(2):
        seconds = sort_times(sort, numbers)
        assert isinstance(seconds, float)
        assert seconds >= 0
        assert numbers == old


def test_save(tmp_path, measurements) -> None:
    """Все результаты попадают в CSV без потерь."""
    path = tmp_path / "times.csv"
    save_results(str(path), measurements["results"])

    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        assert reader.fieldnames == [
            "algorithm",
            "data_type",
            "size",
            "repeat",
            "seconds",
        ]

    assert len(rows) == len(measurements["results"])
    for row, expected in zip(rows, measurements["results"]):
        assert row["algorithm"] == expected["algorithm"]
        assert row["data_type"] == expected["data_type"]
        assert int(row["size"]) == expected["size"]
        assert int(row["repeat"]) == expected["repeat"]
        assert float(row["seconds"]) == expected["seconds"]


def test_save_empty(tmp_path, read_example) -> None:
    """Для пустых результатов записывается только заголовок."""
    path = tmp_path / "empty.csv"
    save_results(str(path), read_example("empty.json"))
    with path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        assert reader.fieldnames
        assert list(reader) == []
