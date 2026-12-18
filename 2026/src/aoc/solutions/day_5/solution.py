from abc import ABC
from abc import abstractmethod
from collections.abc import Generator

from ...solution import Solution as _Solution


class Instruction(ABC):
    @abstractmethod
    def __call__(self, current: int) -> int:
        """Performs the operation on the `current` value.

        Args:
            current (int): Current value.

        Returns:
            int: Returns the new value.
        """

    @classmethod
    def parse(cls, operations: str) -> Generator['Instruction']:
        for operation in operations.split():
            if not operation.startswith('[') or not operation.endswith(']'):
                raise ValueError(
                    f'Expected bracketed operation but got {operation!r}'
                )

            match operation[1:-1]:
                case s if s.startswith('*'):
                    value = cls._parse_int(s[1:])
                    yield Multiply(value=value)

                case s if s.startswith('/'):
                    value = cls._parse_int(s[1:])
                    yield Divide(value=value)

                case s if '->' in s:
                    raw_a, raw_b = s.split('->')
                    a, b = cls._parse_int(raw_a), cls._parse_int(raw_b)
                    yield Replace(a, b)

                case 'oct':
                    yield Octal()

                case 'bksp':
                    yield Backspace()

                case s if s.isnumeric():
                    yield Append(cls._parse_int(s))

                case _:
                    raise ValueError(f'Unknown instruction {operation!r}.')

    @classmethod
    def _parse_int(cls, raw: str) -> int:
        """Try to parse `raw` as integer.

        Args:
            raw (str): Raw value.

        Raises:
            ValueError: Raised if the value is not a valid integer.

        Returns:
            int: Returns the parsed integer.
        """
        try:
            return int(raw)
        except ValueError as e:
            raise ValueError(f'Expected integer but got {raw!r}.') from e


class Append(Instruction):
    """Appends the value to the current value.

    Args:
        value (int): Value.
    """

    def __init__(self, value: int) -> None:
        self.value = value

    def __call__(self, current: int) -> int:
        if current == 0:
            return self.value
        return int(f'{current}{self.value}')

    def __str__(self):
        return f'[{self.value}]'


class Multiply(Instruction):
    """Multiplies value with the current value.

    Args:
        value (int): Value.
    """

    def __init__(self, value: int) -> None:
        self.value = value

    def __call__(self, current: int) -> int:
        return current * self.value

    def __str__(self):
        return f'[*{self.value}]'


class Divide(Instruction):
    """Divides (floor) the current value by value.

    Args:
        value (int): Value.
    """

    def __init__(self, value: int) -> None:
        self.value = value

    def __call__(self, current: int) -> int:
        return current // self.value

    def __str__(self):
        return f'[/{self.value}]'


class Replace(Instruction):
    """Replaces the occurences of `old` with `new` in the current value.

    Args:
        old (int): Digit to replace.
        new (int): Digit to replace it with.
    """

    def __init__(self, old: str | int, new: str | int) -> None:
        self.old = str(old)
        self.new = str(new)

    def __call__(self, current: int) -> int:
        result = str(current).replace(self.old, self.new)
        return int(result)

    def __str__(self):
        return f'[{self.old}->{self.new}]'


class Octal(Instruction):
    """Replaces the current value with the digits of its octal representation.
    For example, 123 in octal is o173, thus the value becomes 173.
    """

    def __call__(self, current: int) -> int:
        return int(oct(current)[2:])

    def __str__(self):
        return '[oct]'


class Backspace(Instruction):
    """removes the rightmost digit of the current value. If the value is a
    single digit, then the value is replaced with 0.
    """

    def __call__(self, current: int) -> int:
        value = str(current)[:-1]
        return int(value or '0')

    def __str__(self):
        return '[bksp]'


class Solution(_Solution[str, int]):
    def __init__(self, session_cookie: str) -> None:
        super().__init__(
            day=5,
            session_cookie=session_cookie,
        )

    def part_1(self, inputs: str) -> int:
        instructions = list(Instruction.parse(inputs))

        results: set[int] = set()
        for op_1 in instructions:
            current = op_1(0)

            for op_2 in instructions:
                current_2 = op_2(current)

                for op_3 in instructions:
                    result = op_3(current_2)

                    # print(f'Found {result} with {op_1} {op_2} {op_3}')
                    results.add(result)

        return sum(results)

    def part_2(self, inputs: str) -> int:

        instructions = list(Instruction.parse(inputs))

        total: set[int] = set()

        currents: set[int] = {0}
        i = 0
        max_iter = 20
        while i < max_iter:
            len_total = len(total)
            results: set[int] = set()

            for instr in instructions:
                for current in currents:
                    result = instr(current)

                    if result <= 9999:
                        results.add(result)

            total |= results
            currents = results
            i += 1

            if len_total == len(total):
                print(f'Converged after {i} iterations.')
                break
        else:
            print(f'Failed to converge after {max_iter} iterations.')

        return sum(total)
