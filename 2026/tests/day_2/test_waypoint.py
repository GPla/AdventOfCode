import pytest

from aoc.solutions.day_2.solution import Waypoint


@pytest.mark.parametrize(
    'start,to,exp',
    [
        *((waypoint, waypoint, Waypoint.length()) for waypoint in Waypoint),
        (Waypoint.GREEN, Waypoint.BLUE, 1),
        (Waypoint.ORANGE, Waypoint.RED, 5),
        (Waypoint.VIOLET, Waypoint.RED, 1),
        (Waypoint.RED, Waypoint.VIOLET, 5),
        (Waypoint.BLUE, Waypoint.YELLOW, 4),
    ],
)
def test_Waypoint_distance_to(
    start: Waypoint,
    to: Waypoint,
    exp: int,
) -> None:

    result = start.distance_to(to)

    assert result == exp
