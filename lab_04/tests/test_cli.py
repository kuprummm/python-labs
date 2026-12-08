import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def run_cli(args: list[str], path: Path) -> subprocess.CompletedProcess:
    """Запустить программу в отдельной папке."""
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    return subprocess.run(
        [sys.executable, "-m", "algolab", *args],
        cwd=path,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=30,
    )


def test_help(tmp_path: Path) -> None:
    """Можно посмотреть список команд."""
    result = run_cli(["--help"], tmp_path)
    assert result.returncode == 0
    for command in ["gcd", "sort", "select", "benchmark"]:
        assert command in result.stdout


def test_gcd(tmp_path: Path) -> None:
    """Оба способа находят правильный НОД."""
    cases = json.loads((EXAMPLES / "gcd.json").read_text(encoding="utf-8"))
    for case in cases:
        result = run_cli(["gcd", str(case["a"]), str(case["b"])], tmp_path)
        assert result.returncode == 0
        assert result.stdout.splitlines() == [
            f"Через цикл: {case['expected']}",
            f"Через рекурсию: {case['expected']}",
        ]


def test_select(tmp_path: Path) -> None:
    """Через команду можно найти второй элемент."""
    numbers = json.loads((EXAMPLES / "numbers.json").read_text(encoding="utf-8"))
    result = run_cli(["select", "2", *map(str, numbers)], tmp_path)
    assert result.returncode == 0
    assert int(result.stdout) == sorted(numbers)[1]


@pytest.mark.parametrize(
    "args",
    [
        ["gcd", "abc", "12"],
    ],
)
def test_error(tmp_path: Path, args: list[str]) -> None:
    """При неправильном вводе есть сообщение, а не traceback."""
    result = run_cli(args, tmp_path)
    assert result.returncode == 2
    assert result.stderr.strip()
    assert "Traceback" not in result.stderr
    assert not list(tmp_path.iterdir())
