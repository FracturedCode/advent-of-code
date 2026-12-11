from functools import reduce
from py_linq import Enumerable
from lib import check_and_submit
from itertools import product
from re import sub

def safety(acc: int, statement: str) -> int:
    new = operate(acc, statement)
    return new if len(str(new)) <= 4 else acc

def operate(acc: int, statement: str) -> int:
    if statement[0] == "*":
        return acc * int(statement[1:])
    elif statement[0] == "/":
        return acc // int(statement[1:])
    elif statement == "oct":
        return int(oct(int(acc))[2:])
    elif statement == "bksp":
        return acc // 10
    elif "->" in statement:
        fr, _, to = statement.partition("->")
        return int(str(acc).replace(fr, to))
    elif int(statement):
        return int(statement) if acc == 0 else int(str(acc) + statement)

def solve_part_1(data: str) -> int:
    buttons = sub(r"[\[\]]", "", data.strip()).split(" ")
    return (Enumerable(range(1, 4))
        .select_many(lambda n: product(buttons, repeat=n))
        .select(lambda x: reduce(safety, x, 0))
        .distinct()
        .sum()
        .as_integer_ratio()[0]
    )

def solve_part_2(data: str) -> int:
    buttons = sub(r"[\[\]]", "", data.strip()).split(" ")
    seen = set()
    to_search = {0}
    while to_search:
        search = to_search.pop()
        seen.add(search)
        for button in buttons:
            new_acc = safety(search, button)
            if new_acc not in seen and new_acc not in to_search:
                to_search.add(new_acc)
    return sum(seen)

if __name__ == "__main__":
    check_and_submit(5, "a", solve_part_1)
    check_and_submit(5, "b", solve_part_2)
