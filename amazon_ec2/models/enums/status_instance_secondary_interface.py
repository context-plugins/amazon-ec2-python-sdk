from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceSecondaryInterface(str, Enum):
    """The status of the secondary interface."""

    AVAILABLE = "available"
    IN_USE = "in-use"

    __str__ = str.__str__


StatusInstanceSecondaryInterfaceOrStr: TypeAlias = Annotated[
    StatusInstanceSecondaryInterface | str, open_enum_validator(StatusInstanceSecondaryInterface)
]
