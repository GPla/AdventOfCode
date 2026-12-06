import importlib
from abc import abstractmethod
from functools import cached_property
from pathlib import Path
from posixpath import join as urljoin
from types import GenericAlias
from typing import Literal
from typing import NamedTuple
from typing import get_args

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

__all__ = [
    'Solution',
]


class PuzzlePaths(NamedTuple):
    part_1: Path
    part_2: Path


class Solution[
    InputT: str | list[int] | list[str],
    OutputT: int | str,
]:
    """Base class for all solutions.

    Args:
        day (int): Day.
        session_cookie (str): Value of session cookie used for auth.
    """

    def __init__(self, *, day: int, session_cookie: str) -> None:
        assert 1 <= day <= 24, 'Day must be between 1 and 24.'
        self.day = day
        self.url = f'https://adventofcode.com/2026/day/{day}'

        self.day_dir = Path(__file__).parent / 'solutions' / f'day_{day}'
        self.day_dir.mkdir(parents=True, exist_ok=True)
        self.inputs_path = self.day_dir / 'inputs.txt'
        self.puzzle_paths: PuzzlePaths = PuzzlePaths(
            self.day_dir / 'part_1.md',
            self.day_dir / 'part_2.md',
        )

        session = requests.Session()
        session.cookies.set('session', session_cookie)
        self.session = session

    @cached_property
    def input_dtype(self) -> type | GenericAlias:
        """
        Returns:
            type | GenericAlias: Returns the dtype of `InputT` during runtime.
        """
        for base in getattr(type(self), '__orig_bases__', ()):
            args = get_args(base)
            if args:
                return args[0]

        raise RuntimeError('Could not identify the input dtype.')

    @cached_property
    def output_dtype(self) -> type:
        """
        Returns:
            type: Returns the dtype of `OutputT` during runtime.
        """
        for base in getattr(type(self), '__orig_bases__', ()):
            args = get_args(base)
            if args:
                return args[1]

        raise RuntimeError('Could not identify the output dtype.')

    def _make_request(
        self,
        path: str = '',
        *,
        raise_on_error: bool = True,
    ) -> requests.Response:
        """Makes an authenticated request.

        Args:
            path (str): Path to relative to the day url.
            raise_on_error (bool, optional): If true, then an error is raised
              if the status_code != 200. Defaults to True.

        Returns:
            requests.Response: Returns the response.
        """
        url = urljoin(self.url, path) if path else self.url
        response = self.session.get(url)

        if raise_on_error:
            response.raise_for_status()

        return response

    def download_puzzle(self, part: Literal[1, 2]) -> Path:
        """Downloads and extracts the puzzle description.

        Args:
            part (1, 2): Part to download the description for.

        Raises:
            RuntimeError: Raised if the extraction failed.

        Returns:
            Path: Returns the path.
        """
        path = self.puzzle_paths[part - 1]
        if path.is_file():
            return path

        response = self._make_request()

        soup = BeautifulSoup(response.content, 'html.parser')
        content = soup.find_all('article', class_='day-desc')

        if len(content) < part:
            raise RuntimeError(
                f'No description found for part {part}. '
                'Previous part(s) not solved yet.'
            )

        path.write_text(md(str(content[part - 1])))

        return path

    def download_inputs(self) -> Path:
        """Download the input to the puzzle from /day/{day}/input to input.txt.

        Raises:
            RuntimeError: Raised if the request failed.
        """
        if self.inputs_path.is_file():
            return self.inputs_path

        response = self._make_request('input')

        self.inputs_path.parent.mkdir(parents=True, exist_ok=True)
        self.inputs_path.write_bytes(response.content)

        return self.inputs_path

    def read_inputs(self) -> InputT:
        """Reads the input from the input file.

        Returns:
            list[Any]: Returns the input (lines of text).
        """

        if not self.inputs_path.is_file():
            self.download_inputs()

        input = self.inputs_path.read_text().strip()

        dtype = self.input_dtype
        if isinstance(dtype, type):
            return dtype(input)

        input = input.splitlines()
        item_dtype = get_args(dtype)[0]
        return [item_dtype(item) for item in input]  # ty: ignore

    def run(self, part: Literal[1, 2]) -> int:
        """Runs the solution of a given `part`.

        Args:
            part (int): Part of the puzzle.

        Returns:
            int: Returns the solution.
        """
        method = getattr(self, f'part_{part}')

        self.download_puzzle(part=part)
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
            module = importlib.import_module(
                f'aoc.solutions.day_{day}.solution'
            )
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
