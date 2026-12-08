from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateHostReservation(str, Enum):
    """The state of the reservation."""

    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"
    SCHEDULED = "scheduled"
    PENDING = "pending"
    FAILED = "failed"
    DELAYED = "delayed"
    UNSUPPORTED = "unsupported"
    PAYMENT_PENDING = "payment-pending"
    PAYMENT_FAILED = "payment-failed"
    RETIRED = "retired"

    __str__ = str.__str__


StateHostReservationOrStr: TypeAlias = Annotated[StateHostReservation | str, open_enum_validator(StateHostReservation)]
