from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecondaryInterfaceType(str, Enum):
    """The type of secondary interface."""

    SECONDARY = "secondary"

    __str__ = str.__str__


SecondaryInterfaceTypeOrStr: TypeAlias = Annotated[
    SecondaryInterfaceType | str, open_enum_validator(SecondaryInterfaceType)
]
