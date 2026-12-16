import time
import traceback
from typing import Literal

from pydantic import AliasChoices
from pydantic import BaseModel
from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic_settings import CliApp
from pydantic_settings import CliImplicitFlag
from pydantic_settings import CliSubCommand
from pydantic_settings import SettingsConfigDict
from pydantic_settings import get_subcommand
from rich.console import Console
from rich.markdown import Markdown

from .solution import Solution
from .terminal import Level
from .terminal import cprint

__all__ = [
    'advent_cli',
]


class Solve(BaseModel):
    """Run the solution for a day."""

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

    upload: bool = Field(
        False,
        description='Uploads the solution.',
        validation_alias=AliasChoices('u', 'upload'),
    )

    def cli_cmd(self, session: str, verbose: bool):
        solution = Solution.get_day(self.day, session=session)

        console = Console()
        parts = [int(self.part)] if self.part != 'all' else [1, 2]
        for part in parts:
            start_time = time.perf_counter()
            result = solution.run(part=part)
            run_time = time.perf_counter() - start_time

            if verbose:
                path = solution.puzzle_paths[part - 1]
                if path.is_file():
                    console.print(
                        Markdown(path.read_text()),
                        new_line_start=True,
                    )
                else:
                    cprint(
                        f'\nDescription of part {part} not available.',
                        level=Level.WARNING,
                    )
            else:
                cprint(f'\nDay {self.day} - Part {part}', level=Level.INFO)

            cprint(f'Solution: {result}', level=Level.SUCCESS)
            cprint(f'It took {run_time:.4f}s to run.', level=Level.SUCCESS)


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

    verbose: CliImplicitFlag[bool] = Field(
        True,
        description='Verbose output includes the puzzle description.',
    )

    solve: CliSubCommand[Solve] = Field(
        description='Run the solution for a given day.',
    )

    model_config = SettingsConfigDict(
        env_file='.env',
    )

    def cli_cmd(self) -> None:
        sub_cmd = get_subcommand(self)
        sub_cmd.cli_cmd(  # ty: ignore
            session=self.session,
            verbose=self.verbose,
        )


def advent_cli():
    try:
        CliApp.run(Root)
    except Exception as e:
        cprint(str(e), level=Level.ERROR)
        traceback.print_exc()
