from enum import StrEnum
from functools import cache
from itertools import pairwise

from ...solution import Solution as _Solution


class Waypoint(StrEnum):
    RED = 'r'
    ORANGE = 'o'
    YELLOW = 'y'
    GREEN = 'g'
    BLUE = 'b'
    VIOLET = 'v'

    @classmethod
    @cache
    def order_map(cls) -> dict['Waypoint', int]:
        """
        Returns:
            dict[Waypoint, int]: Returns a mapping of waypoint to index.
        """
        return {member: idx for idx, member in enumerate(cls, start=1)}

    @classmethod
    @cache
    def length(cls) -> int:
        """
        Returns:
            int: Returns the number of waypoints.
        """
        return len(cls.order_map())

    @property
    def rank(self) -> int:
        """
        Returns:
            int: Returns the index of the waypoint.
        """
        return self.order_map()[self]

    def distance_to(self, waypoint: 'Waypoint') -> int:
        """Calculates the distance between the current waypoint and the given
        one.

        Args:
            waypoint (Waypoint): Target waypoint.

        Returns:
            int: Returns the distance.
        """
        if waypoint == self:
            return self.length()

        return ((waypoint.rank - self.rank) + self.length()) % self.length()


class Solution(_Solution[str, int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=2,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: str) -> int:
        inputs = f'r{inputs}'
        distance = sum(
            [
                Waypoint(current).distance_to(Waypoint(next))
                for current, next in pairwise(inputs)
            ]
        )

        return distance

    def part_2(self, inputs: str) -> int:

        sorted_inputs = ''.join(
            sorted(
                inputs,
                key=lambda value: (
                    Waypoint(value).rank
                    if value != 'r'
                    else Waypoint.length() + 1
                ),
                reverse=True,
            )
        )

        return self.part_1(sorted_inputs)
