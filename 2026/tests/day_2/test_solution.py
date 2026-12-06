import pytest

from aoc.solutions.day_2.solution import Solution


@pytest.mark.parametrize(
    'inputs,exp',
    [
        ('roygbv', 11),
        ('vbgyor', 30),
        ('vvvvvv', 35),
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
        ('vrvbvg', 33),
        ('groovyyoyo', 55),
        ('roygbvroygbvroygbv', 103),
    ],
)
def test_Solution_part2(
    inputs: str,
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_2(inputs=inputs)

    assert result == exp
