from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterruptionType(str, Enum):
    """The type of interruption policy applied to the interruptible reservation."""

    ADHOC = "adhoc"

    __str__ = str.__str__


InterruptionTypeOrStr: TypeAlias = Annotated[InterruptionType | str, open_enum_validator(InterruptionType)]
