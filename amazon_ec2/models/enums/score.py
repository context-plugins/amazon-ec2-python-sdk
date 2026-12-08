from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Score(str, Enum):
    """How well the combination can support the requested capacity right now. high means that the combination holds
    several times the requested amount. medium means that it can cover the request with little to spare. low means that
    it holds less than the requested amount."""

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    UNSUPPORTED = "unsupported"

    __str__ = str.__str__


ScoreOrStr: TypeAlias = Annotated[Score | str, open_enum_validator(Score)]
