from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ZeroSizePreferenceVariantWscznv(str, Enum):
    """Specifies the behavior for the interruptible Capacity Reservation when you reduce its allocation to zero
    instances. Specify retain to keep the interruptible Capacity Reservation active at zero capacity so that you can
    allocate instances to it again later. Specify default to cancel the interruptible Capacity Reservation and return
    the capacity to your source Capacity Reservation. The default value is default."""

    RETAIN = "retain"
    DEFAULT = "default"

    __str__ = str.__str__


ZeroSizePreferenceVariantWscznvOrStr: TypeAlias = Annotated[
    ZeroSizePreferenceVariantWscznv | str, open_enum_validator(ZeroSizePreferenceVariantWscznv)
]
