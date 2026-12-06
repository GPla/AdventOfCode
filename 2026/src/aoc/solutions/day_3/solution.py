from ...solution import Solution as _Solution


class Solution(_Solution[list[str], int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=3,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: list[str]) -> int:
        return 0

    def part_2(self, inputs: list[str]) -> int:
        return 0
