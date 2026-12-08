from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusWithoutInitializing(str, Enum):
    """The status of all instances listed."""

    OK = "ok"
    IMPAIRED = "impaired"

    __str__ = str.__str__


StatusWithoutInitializingOrStr: TypeAlias = Annotated[
    StatusWithoutInitializing | str, open_enum_validator(StatusWithoutInitializing)
]
