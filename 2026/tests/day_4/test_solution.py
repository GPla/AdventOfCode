import pytest

from aoc.solutions.day_4.solution import Solution


@pytest.mark.parametrize(
    'inputs,exp',
    [
        (['rgbrgbrgbr'], 3),
        (['?rv'], 2),
        (['o??v???y'], 5),
        (['??bg?v??'], 4),
        (['??b?????'], 1),
        (['???'], 1),
        (
            [
                'rgbrgbrgbr',
                '?rv',
                'o??v???y',
                '??bg?v??',
                '??b?????',
                '???',
            ],
            16,
        ),
    ],
)
def test_Solution_part1(
    inputs: list[str],
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_1(inputs=inputs)

    assert result == exp


@pytest.mark.parametrize(
    'inputs,exp',
    [
        (
            [
                'rro??',
                '?g',
                '?g???',
                '??r?????',
                '??g?',
                '??',
                'yy?v?o',
                '???v',
                'b?g??',
                '?y??v?or',
                '????r?o',
                '??',
                '?????',
                '?r??v?r',
            ],
            16,
        ),
    ],
)
def test_Solution_part2(
    inputs: list[str],
    exp: int,
) -> None:

    solution = Solution(session_cookie='')

    result = solution.part_2(inputs=inputs)

    assert result == exp
