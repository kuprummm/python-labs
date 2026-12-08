import copy

import pytest

from algolab.report import average_results, write_report


def test_average(measurements) -> None:
    """Повторы объединяются, а среднее считается правильно."""
    rows = measurements["results"]
    old = copy.deepcopy(rows)
    result = average_results(rows)

    assert len(result) == len(measurements["expected"])
    for row, expected in zip(result, measurements["expected"]):
        assert row["algorithm"] == expected["algorithm"]
        assert row["data_type"] == expected["data_type"]
        assert row["size"] == expected["size"]
        assert row["repeats"] == expected["repeats"]
        assert row["average_seconds"] == pytest.approx(expected["average_seconds"])
    assert rows == old


def test_empty(read_example) -> None:
    """Для пустых результатов нет средних значений."""
    assert average_results(read_example("empty.json")) == []


def test_report(tmp_path, measurements) -> None:
    """В отчёте есть сид и правильные строки таблицы."""
    path = tmp_path / "report.md"
    write_report(str(path), measurements["results"], measurements["seed"])
    text = path.read_text(encoding="utf-8")

    assert "# Сравнение сортировок" in text
    assert str(measurements["seed"]) in text
    assert "В этих замерах быстрее вставки." in text
    assert "В этих замерах быстрее слияние." in text
    assert "Время одинаковое." in text
    for row in measurements["expected"]:
        assert (
            f"| {row['algorithm']} | {row['data_type']} | {row['size']} "
            f"| {row['repeats']} | {row['average_seconds']:.6f} |"
        ) in text


def test_empty_report(tmp_path, read_example, settings) -> None:
    """Пустые результаты не мешают записать заголовок отчёта."""
    path = tmp_path / "empty.md"
    write_report(str(path), read_example("empty.json"), settings["seeds"][0])
    assert "# Сравнение сортировок" in path.read_text(encoding="utf-8")
