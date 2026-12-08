from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationEndDateType(str, Enum):
    """The type of end date for the capacity reservation. This indicates whether the reservation has a fixed end date,
    is open-ended, or follows a specific termination pattern."""

    LIMITED = "limited"
    UNLIMITED = "unlimited"

    __str__ = str.__str__


ReservationEndDateTypeOrStr: TypeAlias = Annotated[
    ReservationEndDateType | str, open_enum_validator(ReservationEndDateType)
]
