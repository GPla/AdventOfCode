import pytest

from aoc.solutions.day_1.solution import Solution

TEST_INPUT = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


@pytest.mark.parametrize(
    'inputs,exp',
    [
        (TEST_INPUT, 186276),
    ],
)
def test_Solution_part1(
    inputs: list[int],
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_1(inputs=inputs)

    assert result == exp


@pytest.mark.parametrize(
    'inputs,exp',
    [
        (TEST_INPUT, 193050),
    ],
)
def test_Solution_part2(
    inputs: list[int],
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_2(inputs=inputs)

    assert result == exp
