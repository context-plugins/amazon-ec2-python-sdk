from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersistRoutesState(str, Enum):
    """The current state of route persistence for the route server."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    RESETTING = "resetting"
    DISABLING = "disabling"
    DISABLED = "disabled"
    MODIFYING = "modifying"

    __str__ = str.__str__


PersistRoutesStateOrStr: TypeAlias = Annotated[PersistRoutesState | str, open_enum_validator(PersistRoutesState)]
