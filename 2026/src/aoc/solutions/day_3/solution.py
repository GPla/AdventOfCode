from functools import lru_cache

from ...solution import Solution as _Solution

Coordinate = tuple[int, int]


class Matrix:
    """Matrix.

    Args:
        rows (list[str]): List of rows.
    """

    def __init__(self, rows: list[str]) -> None:
        self._rows = rows

    @property
    def rows(self) -> int:
        """
        Returns:
            int: Returns the number of rows in the matrix.
        """
        return len(self._rows)

    @property
    def cols(self) -> int:
        """
        Returns:
            int: Returns the number of columns in the matrix.
        """
        return len(self._rows[0])

    def _get_row(self, row: int) -> str:
        assert 0 <= row <= len(self._rows) - 1, f'row {row!r} out of bound.'
        return self._rows[row]

    @lru_cache(maxsize=256)  # noqa
    def get(self, row: int, col: int) -> bool:
        """Check the field at coordinates (`row`, `col`).

        Args:
            row (int): Row index.
            col (int): Column index.

        Returns:
            bool: Returns if the field is not empty.
        """
        row_ = self._get_row(row)
        assert 0 <= col <= len(row_) - 1, f'col {col!r} out of bound'
        return row_[col] == '#'

    def find(self, row: int) -> list[Coordinate]:
        """Find all `1`s in a given `row`.

        Args:
            row (int): Row index.

        Returns:
            list[tuple[int, int]]: Returns a list of coordinates.
        """
        return [
            (row, col)
            for col, item in enumerate(self._get_row(row))
            if item == '#'
        ]


class Solution(_Solution[list[str], int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=3,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: list[str]) -> int:
        matrix = Matrix(inputs)
        found = 0

        # rows-1; last row cant start square
        for row in range(matrix.rows - 1):
            fields = matrix.find(row)

            if len(fields) < 2:
                continue

            # scan to right only; dont look left or up
            for i, (_, col_i) in enumerate(fields[:-1]):
                for _, col_j in fields[(i + 1) :]:
                    row_h = row + abs(col_j - col_i)

                    if row_h >= matrix.rows:
                        continue

                    if not matrix.get(row_h, col_i):
                        continue

                    if not matrix.get(row_h, col_j):
                        continue

                    found += 1

        return found

    def part_2(self, inputs: list[str]) -> int:
        return 0
