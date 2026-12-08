from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyCapacityReservationInfo(str, Enum):
    """The tenancy of the Capacity Reservation."""

    DEFAULT = "default"
    DEDICATED = "dedicated"

    __str__ = str.__str__


TenancyCapacityReservationInfoOrStr: TypeAlias = Annotated[
    TenancyCapacityReservationInfo | str, open_enum_validator(TenancyCapacityReservationInfo)
]
