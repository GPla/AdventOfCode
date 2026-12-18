import pytest

from aoc.solutions.day_6.solution import Solution


@pytest.mark.parametrize(
    'inputs,exp',
    [
        (
            [
                '7-8',
                '6-9,8',
                '1-4,6',
                '5-7,6,2',
                '9-2,4',
                '3-1',
                '8-3',
            ],
            '6',
        ),
    ],
)
def test_Solution_part1(
    inputs: list[str],
    exp: str,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_1(inputs=inputs)

    assert result == exp
