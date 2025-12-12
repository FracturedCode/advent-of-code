import itertools
from typing import NamedTuple
import re
from lib import check_and_submit
import operator

# Solution using bfs

class Machine(NamedTuple):
    indicators: int
    buttons: list[int]
    list_buttons: list[list[bool]]
    joltage_requirements: list[int]

    @staticmethod
    def from_str(s: str) -> Machine:
        indicators = s[1:s.index("]")]
        iwidth = len(indicators)
        indicators = int(indicators.translate(str.maketrans('.#', '01')), 2)
        buttons = re.findall(r'\((.*?)\)', s)
        buttons = [[int(wire) for wire in b.split(',')] for b in buttons]
        to_mask = lambda x: sum(1 << (iwidth - 1 - y) for y in x)
        buttons = [to_mask(x) for x in buttons]
        list_buttons = list(map(lambda x: [bool(x & (1 << (iwidth-1-n))) for n in range(iwidth)], buttons))
        jr = [int(x) for x in re.findall(r'\d+', s[s.index("{"):])]
        return Machine(indicators, buttons, list_buttons, jr)

    def fewest_initialization_presses(self) -> int:
        nodes = [0]
        for presses in itertools.count(1):
            new_nodes = []
            for node in nodes:
                for button in self.buttons:
                    new_node = node ^ button # press
                    if new_node == self.indicators:
                        return presses
                    new_nodes.append(new_node)
            nodes = new_nodes
        raise Exception()

    def fewest_joltage_presses(self) -> int:
        jw = len(self.joltage_requirements)
        nodes = [[0] * jw]
        for presses in itertools.count(1):
            new_nodes = []
            for node in nodes:
                for button in self.list_buttons:
                    new_node = list(map(operator.add, node, button)) # press
                    if new_node == self.joltage_requirements:
                        return presses
                    if not any(map(lambda x, y: (x - y) > 0, new_node, self.joltage_requirements)):
                        new_nodes.append(new_node)
            nodes = new_nodes
        raise Exception()
def solve_part_1(data: str) -> int:
    machines = [Machine.from_str(x) for x in data.splitlines()]
    return sum([x.fewest_initialization_presses() for x in machines])

def solve_part_2(data: str) -> int:
    machines = [Machine.from_str(x) for x in data.splitlines()]
    jp = [x.fewest_joltage_presses() for x in machines]
    return sum(jp)

if __name__ == "__main__":
    check_and_submit(10, "a", solve_part_1)
    check_and_submit(10, "b", solve_part_2)