import argparse
import sys
from pathlib import Path

from .benchmark import run_benchmark, save_results
from .errors import AlgotirmError, InvalidInputError
from .quickselect import quickselect
from .recursion import gcd_finder_iterate, gcd_finder_recursive
from .report import write_report
from .sorts import insertion_sort, merge_sort


def build_parser() -> argparse.ArgumentParser:
    """Создать команды программы."""

    parser = argparse.ArgumentParser(description="Алгоритмы и замеры времени")
    commands = parser.add_subparsers(dest="command", required=True)

    gcd_parser = commands.add_parser("gcd", help="Найти НОД двух чисел")
    gcd_parser.add_argument("a", type=int, help="Первое число")
    gcd_parser.add_argument("b", type=int, help="Второе число")

    sort_parser = commands.add_parser("sort", help="Отсортировать числа")
    sort_parser.add_argument("algorithm", choices=["insertion", "merge"])
    sort_parser.add_argument("numbers", type=int, nargs="*", help="Числа списка")

    select_parser = commands.add_parser("select", help="Найти k-й элемент")
    select_parser.add_argument("k", type=int, help="Номер элемента, начиная с 1")
    select_parser.add_argument("numbers", type=int, nargs="*", help="Числа списка")

    benchmark_parser = commands.add_parser("benchmark", help="Сделать замеры и отчёт")
    benchmark_parser.add_argument(
        "--sizes",
        type=int,
        nargs="+",
        default=[100, 1000, 10000],
        help="Размеры списков (по умолчанию: 100 1000 10000)",
    )
    benchmark_parser.add_argument(
        "--repeats",
        type=int,
        default=5,
        help="Повторы, не меньше 5",
    )
    benchmark_parser.add_argument(
        "--seed",
        type=int,
        default=52526767,
        help="Сид генераторов",
    )
    benchmark_parser.add_argument(
        "--csv",
        default="results/benchmark.csv",
        help="Куда сохранить CSV",
    )
    benchmark_parser.add_argument(
        "--report",
        default="results/report.md",
        help="Куда сохранить отчёт",
    )

    return parser


def main() -> int:
    """Запустить выбранную команду."""

    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "gcd":
            print(f"Через цикл: {gcd_finder_iterate(args.a, args.b)}")
            print(f"Через рекурсию: {gcd_finder_recursive(args.a, args.b)}")

        elif args.command == "sort":
            if args.algorithm == "insertion":
                result = insertion_sort(args.numbers)
            else:
                result = merge_sort(args.numbers)
            print(result)

        elif args.command == "select":
            print(quickselect(args.numbers, args.k))

        elif args.command == "benchmark":
            if args.repeats < 5:
                raise InvalidInputError("Нужно не меньше пяти повторов.")
            if any(size < 0 for size in args.sizes):
                raise InvalidInputError("Размеры списков не могут быть отрицательными.")
            if len(set(args.sizes)) != len(args.sizes):
                raise InvalidInputError("Размеры списков не должны повторяться.")

            csv_path = Path(args.csv)
            report_path = Path(args.report)
            if csv_path.resolve() == report_path.resolve():
                raise InvalidInputError("Для CSV и отчёта нужны разные файлы.")
            if csv_path.is_dir() or report_path.is_dir():
                raise InvalidInputError("Укажи имена файлов, а не папки.")

            csv_path.parent.mkdir(parents=True, exist_ok=True)
            report_path.parent.mkdir(parents=True, exist_ok=True)

            print("Делаем замеры...")
            results = run_benchmark(args.sizes, args.repeats, args.seed)
            save_results(str(csv_path), results)
            write_report(str(report_path), results, args.seed)

            print(f"CSV сохранён: {csv_path}")
            print(f"Отчёт сохранён: {report_path}")

    except (AlgotirmError, InvalidInputError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 2
    except RecursionError:
        print("Ошибка: превышена глубина рекурсии Python.", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nРабота остановлена.", file=sys.stderr)
        return 130

    return 0
