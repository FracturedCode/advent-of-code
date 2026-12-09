from py_linq import Enumerable
from lib import check_and_submit

def has_solution(barcode: str, length: int) -> bool:
    instructions = ["?"] * length
    for c in enumerate(barcode):
        if c[1] == "?":
            continue
        i = c[0] % length
        if instructions[i] not in ["?", c[1]]:
            return False
        instructions[i] = c[1]
    return True

def min_instructions(barcode: str) -> int:
    return Enumerable(range(1, len(barcode) + 1)).first(lambda l: has_solution(barcode, l))

def solve_part_1(data: str) -> int:
    return int(Enumerable(data.strip().splitlines()).sum(min_instructions))

def solve_part_2(data: str) -> int:
    return min_instructions(data.strip().replace("\n", ""))


if __name__ == "__main__":
    check_and_submit(4, "a", solve_part_1)
    check_and_submit(4, "b", solve_part_2)