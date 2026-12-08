from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVolumeRecycleBinInfo(str, Enum):
    """The state of the volume."""

    CREATING = "creating"
    AVAILABLE = "available"
    IN_USE = "in-use"
    DELETING = "deleting"
    DELETED = "deleted"
    ERROR = "error"

    __str__ = str.__str__


StateVolumeRecycleBinInfoOrStr: TypeAlias = Annotated[
    StateVolumeRecycleBinInfo | str, open_enum_validator(StateVolumeRecycleBinInfo)
]
