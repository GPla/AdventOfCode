import pytest

from aoc.solutions.day_5.solution import Solution


@pytest.mark.parametrize(
    'inputs,exp',
    [
        ('[9] [*9] [/2] [1->9] [oct] [bksp]', 4268),
    ],
)
def test_Solution_part1(
    inputs: str,
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_1(inputs=inputs)

    assert result == exp


@pytest.mark.parametrize(
    'inputs,exp',
    [
        ('[9] [*9] [/2] [1->9] [oct] [bksp]', 35332647),
    ],
)
def test_Solution_part2(
    inputs: str,
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_2(inputs=inputs)

    assert result == exp
