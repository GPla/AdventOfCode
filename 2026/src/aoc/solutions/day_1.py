from functools import reduce
from typing import Any
from aoc import Solution as _Solution
from collections import Counter
from operator import mul


class Solution(_Solution[int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=1,
            session_cookie=session_cookie,
        )

    def read_inputs(self) -> list[int]:
        inputs = super().read_inputs()
        return [int(item) for item in inputs]

    def part_1(self, inputs : list[int]) -> str:
        counter = Counter(inputs)
        most_common = counter.most_common(3)
        return reduce(mul, [value for value, _ in most_common])

    def part_2(self, inputs : list[int]) -> str:
        counter = Counter(inputs)
        least_common = counter.most_common()[-3:]
        return reduce(mul, [value for value, _ in least_common])