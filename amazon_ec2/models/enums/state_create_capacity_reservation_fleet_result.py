from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCreateCapacityReservationFleetResult(str, Enum):
    """The status of the Capacity Reservation Fleet."""

    SUBMITTED = "submitted"
    MODIFYING = "modifying"
    ACTIVE = "active"
    PARTIALLY_FULFILLED = "partially_fulfilled"
    EXPIRING = "expiring"
    EXPIRED = "expired"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    FAILED = "failed"

    __str__ = str.__str__


StateCreateCapacityReservationFleetResultOrStr: TypeAlias = Annotated[
    StateCreateCapacityReservationFleetResult | str, open_enum_validator(StateCreateCapacityReservationFleetResult)
]
