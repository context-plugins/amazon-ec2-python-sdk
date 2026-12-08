from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameVolumeStatusDetails(str, Enum):
    """The name of the volume status. io-enabled - Indicates the volume I/O status. For more information, see Amazon EBS
    volume status checks. io-performance - Indicates the volume performance status. For more information, see Amazon EBS
    volume status checks. initialization-state - Indicates the status of the volume initialization process. For more
    information, see Initialize Amazon EBS volumes."""

    IO_ENABLED = "io-enabled"
    IO_PERFORMANCE = "io-performance"
    INITIALIZATION_STATE = "initialization-state"

    __str__ = str.__str__


NameVolumeStatusDetailsOrStr: TypeAlias = Annotated[
    NameVolumeStatusDetails | str, open_enum_validator(NameVolumeStatusDetails)
]
