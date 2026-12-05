from typing import ClassVar
from enum import StrEnum

__all__ = [
    'Level',
    'cprint',
    'create_link',
]

END = '\033[0m'

class Level(StrEnum):
    INFO = 'info'
    SUCCESS = 'success'
    WARNING = 'warning'
    ERROR = 'error'

    def to_code(self) -> str:
        """
        Returns:
            str: Returns the unicode.
        """
        match self:
            case self.SUCCESS:
                return '\033[96m'
            case self.ERROR:
                return '\033[91m'
            case self.WARNING:
                return '\033[93m'
            case self.INFO:
                return '\033[94m'


def cprint(text : str, *, level : Level,):
    """Print text in a give color depending on `level`.

    Args:
        text (str): Text to print
        level (Level): Level.
    """
    print(f'{level.to_code()}{text}{END}')

def create_link(url : str, label : str = '') -> str:
    """Create a clickable link in the terminal.

    Args:
        url (str): URL to direct to.
        label (str, optional): Text to show for the URL. Defaults to ''.

    Returns:
        str: Returns the link.
    """
    return f'\033]8;;{url}\033\\{label or url}\033]8;;\033\\'