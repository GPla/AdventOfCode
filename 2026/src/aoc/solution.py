import importlib
from abc import abstractmethod
from pathlib import Path
from typing import get_args
from urllib.parse import urljoin

import requests

__all__ = [
    'Solution',
]


class Solution[InputT: int | str, OutputT: int | str]:
    """Base class for all solutions.

    Args:
        day (int): Day.
        session_cookie (str): Value of session cookie used for auth.
    """

    def __init__(self, *, day: int, session_cookie: str) -> None:
        assert 1 <= day <= 24, 'Day must be between 1 and 24.'
        self.day = day
        self.url = f'https://adventofcode.com/2026/day/{day}/'
        self.inputs_path = Path(__file__).parent / 'inputs' / f'day_{day}.txt'

        session = requests.Session()
        session.cookies.set('session', session_cookie)
        self.session = session

    def get_input_dtype(self) -> type:
        for base in getattr(type(self), '__orig_bases__', ()):
            args = get_args(base)
            if args:
                return args[0]

        return str

    def download_inputs(self) -> None:
        """Download the input to the puzzle from /day/{day}/input to input.txt.

        Raises:
            RuntimeError: Raised if the request failed.
        """
        if self.inputs_path.is_file():
            return

        input_url = urljoin(self.url, 'input')
        response = self.session.get(input_url)

        if response.status_code != 200:
            raise RuntimeError(
                f'Request to {input_url} failed with {response.status_code}.'
            )

        self.inputs_path.parent.mkdir(parents=True, exist_ok=True)
        self.inputs_path.write_bytes(response.content)

    def read_inputs(self) -> list[InputT]:
        """Reads the input from the input file.

        Returns:
            list[Any]: Returns the input (lines of text).
        """

        if not self.inputs_path.is_file():
            self.download_inputs()

        input = self.inputs_path.read_text().splitlines()

        dtype = self.get_input_dtype()
        return [dtype(item) for item in input]

    def run(self, part: int) -> int:
        """Runs the solution of a given `part`.

        Args:
            part (int): Part of the puzzle.

        Returns:
            int: Returns the solution.
        """
        assert 1 <= part <= 3, 'Part must be between 1 and 3.'
        method = getattr(self, f'part_{part}')

        inputs = self.read_inputs()
        return method(inputs=inputs)

    @abstractmethod
    def part_1(self, inputs: InputT) -> OutputT:
        """Solves part 1 of the puzzle.

        Returns:
            Any: Returns the solution for part 1.
        """

    @abstractmethod
    def part_2(self, inputs: InputT) -> OutputT:
        """Solves part 2 of the puzzle.

        Returns:
            str: Returns the solution for part 2.
        """

    @classmethod
    def get_day(cls, day: int, session: str) -> 'Solution':
        """Get a solution for a given `day`.

        Args:
            day (int): Day.
            session (str): Cookie to use for the session.

        Raises:
            ValueError: Raised if the solution was not found.

        Returns:
            Solution: Returns the solution instance for the day.
        """
        try:
            module = importlib.import_module(f'aoc.solutions.day_{day}')
            solution = module.Solution
            return solution(session_cookie=session)
        except ImportError as e:
            raise ValueError(
                f'Could not find solution for day {day}.',
            ) from e
        except KeyError as e:
            raise ValueError(
                f'Day {day} is missing a solution implementation.'
            ) from e
