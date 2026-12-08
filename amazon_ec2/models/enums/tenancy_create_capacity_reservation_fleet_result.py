from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyCreateCapacityReservationFleetResult(str, Enum):
    """Indicates the tenancy of Capacity Reservation Fleet."""

    DEFAULT = "default"

    __str__ = str.__str__


TenancyCreateCapacityReservationFleetResultOrStr: TypeAlias = Annotated[
    TenancyCreateCapacityReservationFleetResult | str, open_enum_validator(TenancyCreateCapacityReservationFleetResult)
]
