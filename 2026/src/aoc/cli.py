from typing import Literal

from pydantic import AliasChoices
from pydantic import BaseModel
from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic_settings import CliApp
from pydantic_settings import CliSubCommand
from pydantic_settings import SettingsConfigDict
from pydantic_settings import get_subcommand

from aoc import Solution

from .terminal import Level
from .terminal import cprint

__all__ = [
    'advent_cli',
]


class Solve(BaseModel):
    day: int = Field(
        description='Day of the event.',
        ge=1,
        le=24,
        validation_alias=AliasChoices('d', 'day'),
    )

    part: Literal['1', '2', 'all'] = Field(
        '1',
        description='Part of the puzzle.',
        validation_alias=AliasChoices('p', 'part'),
    )

    def cli_cmd(self, session: str):
        cprint(f'Day {self.day} - Part {self.part}', level=Level.INFO)
        solution = Solution.get_day(self.day, session=session)

        parts = [int(self.part)] if self.part != 'all' else [1, 2]
        for part in parts:
            result = solution.run(part=part)
            cprint(f'Solution for part {part}: {result}', level=Level.SUCCESS)


class Root(
    BaseSettings,
    cli_parse_args=True,
    cli_exit_on_error=False,
    case_sensitive=False,
):
    """CLI for Advent of Code."""

    session: str = Field(
        description='Value of the session cookie.',
    )

    solve: CliSubCommand[Solve] = Field(
        description='Run the solution for a given day.',
    )

    model_config = SettingsConfigDict(
        env_file='.env',
    )

    def cli_cmd(self) -> None:
        sub_cmd = get_subcommand(self)
        sub_cmd.cli_cmd(session=self.session)  # ty: ignore


def advent_cli():
    try:
        CliApp.run(Root)
    except Exception as e:
        cprint(str(e), level=Level.ERROR)
