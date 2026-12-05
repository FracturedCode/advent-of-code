from py_linq import Enumerable
from lib import check_and_submit

def solve_part_1(data: str) -> int:
    data = Enumerable(data.strip().splitlines())
    return (data.group_by()
        .select(lambda x: (len(x), int(x[0])))
        .order_by_descending(lambda x: x[0])
        .take(3)
        .select(lambda x: x[1])
        .aggregate(lambda x, y: x * y)
    )

def solve_part_2(data: str) -> int:
    data = Enumerable(data.strip().splitlines())
    return (data.group_by()
        .select(lambda x: (len(x), int(x[0])))
        .order_by(lambda x: x[0])
        .take(3)
        .select(lambda x: x[1])
        .aggregate(lambda x, y: x * y)
    )

if __name__ == "__main__":
    check_and_submit(1, "a", solve_part_1)
    check_and_submit(1, "b", solve_part_2)