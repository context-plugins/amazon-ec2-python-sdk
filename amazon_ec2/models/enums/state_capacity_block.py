from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCapacityBlock(str, Enum):
    """The state of the Capacity Block."""

    ACTIVE = "active"
    EXPIRED = "expired"
    UNAVAILABLE = "unavailable"
    CANCELLED = "cancelled"
    FAILED = "failed"
    SCHEDULED = "scheduled"
    PAYMENT_PENDING = "payment-pending"
    PAYMENT_FAILED = "payment-failed"

    __str__ = str.__str__


StateCapacityBlockOrStr: TypeAlias = Annotated[StateCapacityBlock | str, open_enum_validator(StateCapacityBlock)]
