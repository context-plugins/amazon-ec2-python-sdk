from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationState(str, Enum):
    """The current state of the capacity reservation."""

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


ReservationStateOrStr: TypeAlias = Annotated[ReservationState | str, open_enum_validator(ReservationState)]
