from typing import Tuple, NamedTuple
from py_linq import Enumerable
from lib import check_and_submit, Point
import math

class Square(NamedTuple):
    point: int
    length: int

def count_squares_right(data: str, width: int, height: int, point: int) -> list[Square]:
    # point is the zero-based idx in the string, these components are also zero-based
    point_x = point % width
    point_y = point // width # this will incorrectly show rightmost points as on the next height, but that doesn't matter because we filter rightmost points out
    if data[point] == "." or point_x + 1 == width or point_y + 1 == height:
        return []

    squares = []
    len_bound = min(width - 1 - point_x, height - 1 - point_y)
    for length in range(1, len_bound + 1):
        tr = data[point + length]
        bl = data[(point_y + length) * width + point_x]
        br = data[(point_y + length) * width + point_x + length]
        if all(x == "#" for x in [tr, bl, br]):
            squares.append(Square(point, length))

    return squares

def count_squares_right_rotated(data: str, width: int, height: int, point: int) -> list[int]:
    # point is the zero-based idx in the string, these components are also zero-based
    x = point % width
    y = point // width # this will incorrectly show rightmost points as on the next height, but that doesn't matter because we filter rightmost points out
    if data[point] == "." or x + 1 == width or y + 1 == height:
        return []

    # I tried for way too long to iterate over the subgrid of all the points to check before I gave up and used vectors
    # and got lazy with the filtering.
    squares = []
    for v in range(0, min(x + 1, height - y)):
        for u in range(1, width - x):
            tr = Point(x + u, y + v)
            bl = Point(x - v, y + u)
            br = Point(x + u - v, y + u + v)
            sq_points = Enumerable([tr, bl, br])
            in_bounds = lambda p: 0 <= p.x < width and 0 <= p.y < height
            is_tree = lambda p: data[(p.y * height) + p.x] == "#"
            if sq_points.all(in_bounds) and sq_points.all(is_tree):
                squares.append(1) # doesn't matter

    return squares

def solve_part_1(data: str) -> int:
    width = data.index("\n")
    data = data.replace("\n", "")
    height = len(data) // width
    return (Enumerable(enumerate(data)) # enumerate effectively zips char with idx
        .where(lambda x: x[1] == "#")
        .select_many(lambda x: count_squares_right(data, width, height, x[0]))
        .count()
    )

def solve_part_2(data: str) -> int:
    width = data.index("\n")
    data = data.replace("\n", "")
    height = len(data) // width
    return (Enumerable(enumerate(data))
        .where(lambda x: x[1] == "#")
        .select_many(lambda x: count_squares_right_rotated(data, width, height, x[0]))
        .count()
    )

if __name__ == "__main__":
    check_and_submit(3, "a", solve_part_1)
    check_and_submit(3, "b", solve_part_2)