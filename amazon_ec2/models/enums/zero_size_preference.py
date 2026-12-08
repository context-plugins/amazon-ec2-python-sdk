from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ZeroSizePreference(str, Enum):
    """Specifies how Amazon EC2 handles the interruptible Capacity Reservation when you reduce its allocation to zero
    instances. A value of retain keeps the interruptible Capacity Reservation active at zero capacity so that you can
    allocate instances to it again later. A value of default cancels the interruptible Capacity Reservation and returns
    the capacity to your source Capacity Reservation."""

    RETAIN = "retain"
    DEFAULT = "default"

    __str__ = str.__str__


ZeroSizePreferenceOrStr: TypeAlias = Annotated[ZeroSizePreference | str, open_enum_validator(ZeroSizePreference)]
