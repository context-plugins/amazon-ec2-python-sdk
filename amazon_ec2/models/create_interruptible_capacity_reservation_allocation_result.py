from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interruption_type_create_interruptible_capacity_reservation_allocation_result import (
    InterruptionTypeCreateInterruptibleCapacityReservationAllocationResultOrStr,
)
from .enums.status_create_interruptible_capacity_reservation_allocation_result import (
    StatusCreateInterruptibleCapacityReservationAllocationResultOrStr,
)


class CreateInterruptibleCapacityReservationAllocationResult(SdkBaseModel):
    source_capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="SourceCapacityReservationId")
    """The ID of the source Capacity Reservation from which the interruptible Capacity Reservation was created."""

    target_instance_count: Optional[int] = Field(default=UNSET, alias="TargetInstanceCount")
    """The number of instances allocated to the interruptible reservation."""

    status: Optional[StatusCreateInterruptibleCapacityReservationAllocationResultOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The current status of the allocation request (creating, active, updating)."""

    interruption_type: Optional[InterruptionTypeCreateInterruptibleCapacityReservationAllocationResultOrStr] = Field(
        default=UNSET, alias="InterruptionType"
    )
    """The type of interruption applied to the interruptible reservation."""


class CreateInterruptibleCapacityReservationAllocationResultDict(TypedDict):
    source_capacity_reservation_id: NotRequired[str]
    target_instance_count: NotRequired[int]
    status: NotRequired[StatusCreateInterruptibleCapacityReservationAllocationResultOrStr]
    interruption_type: NotRequired[InterruptionTypeCreateInterruptibleCapacityReservationAllocationResultOrStr]
