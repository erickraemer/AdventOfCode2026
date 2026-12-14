from pathlib import Path
from types import MappingProxyType

from aoc26 import DATA
from aoc26.common.executor import Executor

WAYPOINTS = "roygbv"
WAYPOINT_INDEX = MappingProxyType({w: i for i, w in enumerate(WAYPOINTS)})

def read_input(file: Path) -> str:
    data: str = file.read_text().split()[0]

    return data

def calculate_distance(data: str) -> int:
    pos: str = WAYPOINTS[0]
    distance: int = 0

    for m in data:
        distance += (WAYPOINT_INDEX[m] - (WAYPOINT_INDEX[pos] + 1)) % 6 + 1
        pos = m

    return distance

def part_one(file: Path) -> int:
    data: str = read_input(file)
    distance: int = calculate_distance(data)

    return distance

def part_two(file: Path) -> int:
    data = read_input(file)

    order = {v:k for k,v in enumerate(WAYPOINTS[0] + "".join(reversed(WAYPOINTS[1:])))}

    data = list(data)
    data.sort(key=lambda x: order[x])
    data = "".join(data)

    distance = calculate_distance(data)

    return distance


def main():
    executor = Executor(
        test_file=DATA / "t02_01.txt",
        test_file_2=DATA/ "t02_02.txt",
        input_file=DATA / "i02.txt",
        f1=part_one,
        f2=part_two
    )

    executor.test_one(16)
    executor.one("Distance")

    executor.test_two(32)
    executor.two("Distance")


if __name__ == "__main__":
    main()