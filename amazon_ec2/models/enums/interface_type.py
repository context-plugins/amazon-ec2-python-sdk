from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterfaceType(str, Enum):
    """The type of secondary interface."""

    SECONDARY = "secondary"

    __str__ = str.__str__


InterfaceTypeOrStr: TypeAlias = Annotated[InterfaceType | str, open_enum_validator(InterfaceType)]
