from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterruptionTypeInterruptionInfo(str, Enum):
    """The interruption type that determines how instances are terminated when capacity is reclaimed."""

    ADHOC = "adhoc"

    __str__ = str.__str__


InterruptionTypeInterruptionInfoOrStr: TypeAlias = Annotated[
    InterruptionTypeInterruptionInfo | str, open_enum_validator(InterruptionTypeInterruptionInfo)
]
