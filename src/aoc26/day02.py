from pathlib import Path

from src.aoc25 import DATA
from src.aoc25.common.executor import Executor


def read_input(file: Path) -> list[tuple[int, int]]:
    data = file.read_text().replace('\n', '').split(',')
    data = [(int(a[0]), int(a[1])) for a in (d.split('-') for d in data)]

    return data

def part_one(file: Path) -> int:
    data = read_input(file)

    invalid_ids = set()

    for t in data:
        start, stop = t

        if len(str(start)) % 2 == 1:
            start = 10**len(str(start))
            if start > stop:
                continue

        if len(str(stop)) % 2 == 1:
            stop = 10**(len(str(start)))-1
            if stop < start:
                continue

        start = str(start)
        start = start[:len(start)//2]
        start = int(start)

        while True:
            s = str(start) * 2
            s = int(s)

            if s > stop:
                break

            if s >= t[0]:
                invalid_ids.add(s)

            start += 1

    sum_ = sum(invalid_ids)
    return sum_


def part_two():
    pass


def main():
    executor = Executor(
        test_file=DATA / "t02.txt",
        input_file=DATA / "i02.txt",
        f1=part_one,
        f2=part_two
    )

    executor.test_one(1227775554)
    executor.one("Invalid ID Sum")

    # executor.test_two(6)
    # executor.two("Password")


if __name__ == "__main__":
    main()