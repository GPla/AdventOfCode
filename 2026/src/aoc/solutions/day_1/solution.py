from collections import Counter
from functools import reduce
from operator import mul

from ...solution import Solution as _Solution


class Solution(_Solution[list[int], int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=1,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: list[int]) -> int:
        counter = Counter(inputs)
        most_common = counter.most_common(3)
        return reduce(mul, [value for value, _ in most_common])

    def part_2(self, inputs: list[int]) -> int:
        counter = Counter(inputs)
        least_common = counter.most_common()[-3:]
        return reduce(mul, [value for value, _ in least_common])
