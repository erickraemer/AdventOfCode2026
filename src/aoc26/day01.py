import math
from collections import Counter
from pathlib import Path

from aoc26 import DATA
from aoc26.common.executor import Executor


def read_input(file: Path) -> list[int]:
    data = file.read_text().split()
    data = [int(s) for s in data]

    return data


def part_one(file: Path) -> int:
    ids: list[int] = read_input(file)

    top_common = [k for k,v in Counter(ids).most_common()[:3]]
    result = math.prod(top_common)

    return result


def part_two(file: Path) -> int:
    ids: list[int] = read_input(file)

    least_common = [k for k, v in Counter(ids).most_common()[-3:]]
    result = math.prod(least_common)

    return result

def main():
    executor = Executor(
        test_file=DATA / "t01.txt",
        input_file=DATA / "i01.txt",
        f1=part_one,
        f2=part_two
    )

    executor.test_one(186276)
    executor.one("ID product")

    executor.test_two(193050)
    executor.two("ID product")


if __name__ == "__main__":
    main()
