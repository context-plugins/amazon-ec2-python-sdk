from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateInterruptibleCapacityReservationAllocationResult(str, Enum):
    """The current status of the allocation request (creating, active, updating)."""

    PENDING = "pending"
    ACTIVE = "active"
    UPDATING = "updating"
    CANCELING = "canceling"
    CANCELED = "canceled"
    FAILED = "failed"

    __str__ = str.__str__


StatusCreateInterruptibleCapacityReservationAllocationResultOrStr: TypeAlias = Annotated[
    StatusCreateInterruptibleCapacityReservationAllocationResult | str,
    open_enum_validator(StatusCreateInterruptibleCapacityReservationAllocationResult),
]
