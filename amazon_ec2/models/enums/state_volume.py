from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVolume(str, Enum):
    """The volume state."""

    CREATING = "creating"
    AVAILABLE = "available"
    IN_USE = "in-use"
    DELETING = "deleting"
    DELETED = "deleted"
    ERROR = "error"

    __str__ = str.__str__


StateVolumeOrStr: TypeAlias = Annotated[StateVolume | str, open_enum_validator(StateVolume)]
