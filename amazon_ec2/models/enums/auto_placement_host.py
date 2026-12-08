from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoPlacementHost(str, Enum):
    """Whether auto-placement is on or off."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


AutoPlacementHostOrStr: TypeAlias = Annotated[AutoPlacementHost | str, open_enum_validator(AutoPlacementHost)]
