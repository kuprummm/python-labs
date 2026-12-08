import json
from pathlib import Path

import pytest


@pytest.fixture
def examples() -> Path:
    return Path(__file__).resolve().parents[1] / "examples"


@pytest.fixture
def read_example(examples: Path):
    """Прочитать готовый пример."""

    def read(name: str):
        with (examples / name).open(encoding="utf-8") as file:
            return json.load(file)

    return read


@pytest.fixture
def numbers(read_example):
    return read_example("numbers.json")


@pytest.fixture
def settings(read_example):
    return read_example("settings.json")


@pytest.fixture
def measurements(read_example):
    return read_example("measurements.json")
