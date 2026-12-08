from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interruption_type_update_interruptible_capacity_reservation_allocation_result import (
    InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResultOrStr,
)
from .enums.status_pending import StatusPendingOrStr


class UpdateInterruptibleCapacityReservationAllocationResult(SdkBaseModel):
    interruptible_capacity_reservation_id: Optional[str] = Field(
        default=UNSET, alias="InterruptibleCapacityReservationId"
    )
    """The ID of the interruptible Capacity Reservation that was modified."""

    source_capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="SourceCapacityReservationId")
    """The ID of the source Capacity Reservation to which capacity was reclaimed or from which capacity was
    allocated."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The current number of instances allocated to the interruptible reservation."""

    target_instance_count: Optional[int] = Field(default=UNSET, alias="TargetInstanceCount")
    """The requested number of instances for the interruptible Capacity Reservation."""

    status: Optional[StatusPendingOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the allocation (updating during reclamation, active when complete)."""

    interruption_type: Optional[InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResultOrStr] = Field(
        default=UNSET, alias="InterruptionType"
    )
    """The interruption type for the interruptible reservation."""


class UpdateInterruptibleCapacityReservationAllocationResultDict(TypedDict):
    interruptible_capacity_reservation_id: NotRequired[str]
    source_capacity_reservation_id: NotRequired[str]
    instance_count: NotRequired[int]
    target_instance_count: NotRequired[int]
    status: NotRequired[StatusPendingOrStr]
    interruption_type: NotRequired[InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResultOrStr]
