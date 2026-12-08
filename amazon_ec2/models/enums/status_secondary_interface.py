from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSecondaryInterface(str, Enum):
    """The status of the secondary interface."""

    AVAILABLE = "available"
    IN_USE = "in-use"

    __str__ = str.__str__


StatusSecondaryInterfaceOrStr: TypeAlias = Annotated[
    StatusSecondaryInterface | str, open_enum_validator(StatusSecondaryInterface)
]
