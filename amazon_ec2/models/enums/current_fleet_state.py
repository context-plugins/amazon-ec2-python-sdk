from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentFleetState(str, Enum):
    """The current state of the Capacity Reservation Fleet."""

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


CurrentFleetStateOrStr: TypeAlias = Annotated[CurrentFleetState | str, open_enum_validator(CurrentFleetState)]
