from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVolumeStatusInfo(str, Enum):
    """The status of the volume."""

    OK = "ok"
    IMPAIRED = "impaired"
    INSUFFICIENT_DATA = "insufficient-data"
    WARNING = "warning"

    __str__ = str.__str__


StatusVolumeStatusInfoOrStr: TypeAlias = Annotated[
    StatusVolumeStatusInfo | str, open_enum_validator(StatusVolumeStatusInfo)
]
