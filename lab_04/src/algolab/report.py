def average_results(results: list[dict]) -> list[dict]:
    """Посчитать среднее время для каждого случая."""

    groups = {}

    for row in results:
        group_key = (
            row["algorithm"],
            row["data_type"],
            row["size"],
        )

        if group_key not in groups:
            groups[group_key] = []

        groups[group_key].append(row["seconds"])

    averages: list[dict] = []

    for group_key, times in groups.items():
        algorithm, data_type, size = group_key

        averages.append(
            {
                "algorithm": algorithm,
                "data_type": data_type,
                "size": size,
                "repeats": len(times),
                "average_seconds": sum(times) / len(times),
            }
        )

    return averages


def write_report(path: str, results: list[dict], seed: int) -> None:
    """Сохранить отчёт по замерам."""

    averages = average_results(results)

    times = {}
    for row in averages:
        group = (row["data_type"], row["size"])
        if group not in times:
            times[group] = {}
        times[group][row["algorithm"]] = row["average_seconds"]

    with open(path, "w", encoding="utf-8") as file:
        file.write("# Сравнение сортировок\n\n")
        file.write(f"сид: {seed}\n\n")

        file.write("| Сортировка | Данные | Размер | Повторы | Среднее время, с |\n")
        file.write("| --- | --- | --- | --- | --- |\n")
        for row in averages:
            file.write(
                f"| {row['algorithm']} "
                f"| {row['data_type']} "
                f"| {row['size']} "
                f"| {row['repeats']} "
                f"| {row['average_seconds']:.6f} |\n"
            )

        file.write("\n## Что получилось\n\n")
        for group, values in times.items():
            data_type, size = group
            insertion = values["insertion"]
            merge = values["merge"]

            if insertion < merge:
                text = "В этих замерах быстрее вставки."
            elif merge < insertion:
                text = "В этих замерах быстрее слияние."
            else:
                text = "Время одинаковое."

            file.write(
                f"Данные: {data_type}, размер: {size}.\n\n"
                f"Вставки: {insertion:.9f} с. "
                f"Слияние: {merge:.9f} с. {text}\n\n"
            )
