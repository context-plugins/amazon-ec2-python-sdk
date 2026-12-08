from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interruption_type import InterruptionTypeOrStr
from .enums.status_pending import StatusPendingOrStr
from .enums.zero_size_preference import ZeroSizePreferenceOrStr


class InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The current number of instances allocated to the interruptible reservation."""

    target_instance_count: Optional[int] = Field(default=UNSET, alias="TargetInstanceCount")
    """After your modify request, the requested number of instances allocated to interruptible reservation."""

    status: Optional[StatusPendingOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the allocation (updating during reclamation, active when complete)."""

    interruptible_capacity_reservation_id: Optional[str] = Field(
        default=UNSET, alias="InterruptibleCapacityReservationId"
    )
    """The ID of the interruptible Capacity Reservation created from the allocation."""

    interruption_type: Optional[InterruptionTypeOrStr] = Field(default=UNSET, alias="InterruptionType")
    """The type of interruption policy applied to the interruptible reservation."""

    zero_size_preference: Optional[ZeroSizePreferenceOrStr] = Field(default=UNSET, alias="ZeroSizePreference")
    """Specifies how Amazon EC2 handles the interruptible Capacity Reservation when you reduce its allocation to zero
    instances. A value of retain keeps the interruptible Capacity Reservation active at zero capacity so that you can
    allocate instances to it again later. A value of default cancels the interruptible Capacity Reservation and returns
    the capacity to your source Capacity Reservation."""


class InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    instance_count: NotRequired[int]
    target_instance_count: NotRequired[int]
    status: NotRequired[StatusPendingOrStr]
    interruptible_capacity_reservation_id: NotRequired[str]
    interruption_type: NotRequired[InterruptionTypeOrStr]
    zero_size_preference: NotRequired[ZeroSizePreferenceOrStr]
