from ...solution import Solution as _Solution


class Solution(_Solution[str, str]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=2,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: list[str]) -> str:
        return ''

    def part_2(self, inputs: list[str]) -> str:
        return ''
