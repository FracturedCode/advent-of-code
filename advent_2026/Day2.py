from py_linq import Enumerable
from lib import check_and_submit

def solve_part_1(data: str) -> int:
    waypoints = "roygbv"
    return (Enumerable(data.strip())
        .select({waypoints[idx]: idx for idx in range(len(waypoints))}.get)
        .aggregate(lambda acc, wp: (acc[0] + ((wp - acc[1] - 1) % len(waypoints) + 1), wp), (0, 0))
        [0]
    )

def solve_part_2(data: str) -> int:
    waypoints = "roygbv"
    return (Enumerable(data.strip())
        .select({waypoints[idx]: idx for idx in range(len(waypoints))}.get)
        .order_by_descending(lambda x: (x - 1) % 6)
        .aggregate(lambda acc, wp: (acc[0] + ((wp - acc[1] - 1) % len(waypoints) + 1), wp), (0, 0))
        [0]
    )

if __name__ == "__main__":
    check_and_submit(2, "a", solve_part_1)
    check_and_submit(2, "b", solve_part_2)