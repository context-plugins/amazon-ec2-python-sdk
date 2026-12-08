from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ZeroSizePreferenceCapacityReservation(str, Enum):
    """The zero-size preference configured for the interruptible Capacity Reservation. A value of retain keeps the
    interruptible Capacity Reservation active at zero capacity when you reduce its allocation to zero. A value of
    default cancels the interruptible Capacity Reservation when you reduce its allocation to zero."""

    RETAIN = "retain"
    DEFAULT = "default"

    __str__ = str.__str__


ZeroSizePreferenceCapacityReservationOrStr: TypeAlias = Annotated[
    ZeroSizePreferenceCapacityReservation | str, open_enum_validator(ZeroSizePreferenceCapacityReservation)
]
