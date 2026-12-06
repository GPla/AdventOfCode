import pytest

__all__ = [
    'FixtureRequest',
]


class FixtureRequest[paramT](pytest.FixtureRequest):
    param: paramT
