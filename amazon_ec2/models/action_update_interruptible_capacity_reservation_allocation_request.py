from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.zero_size_preference_variant_lzfjir import ZeroSizePreferenceVariantLzfjirOrStr


class ActionUpdateInterruptibleCapacityReservationAllocationRequest(SdkBaseModel):
    action: Literal["UpdateInterruptibleCapacityReservationAllocation"] = Field(
        default="UpdateInterruptibleCapacityReservationAllocation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the source Capacity Reservation containing the interruptible allocation to modify."""

    target_instance_count: Optional[int] = Field(default=UNSET, alias="TargetInstanceCount")
    """The new number of instances to allocate. Enter a higher number to add more capacity to share, or a lower number
    to reclaim capacity to your source Capacity Reservation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response."""

    zero_size_preference: Optional[ZeroSizePreferenceVariantLzfjirOrStr] = Field(
        default=UNSET, alias="ZeroSizePreference"
    )
    """Specifies the updated behavior for the interruptible Capacity Reservation when you reduce its allocation to zero
    instances. Specify retain to keep the interruptible Capacity Reservation active at zero capacity so that you can
    allocate instances to it again later. Specify default to cancel the interruptible Capacity Reservation and return
    the capacity to your source Capacity Reservation."""


class ActionUpdateInterruptibleCapacityReservationAllocationRequestDict(TypedDict):
    action: Literal["UpdateInterruptibleCapacityReservationAllocation"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    target_instance_count: NotRequired[int]
    dry_run: NotRequired[bool]
    zero_size_preference: NotRequired[ZeroSizePreferenceVariantLzfjirOrStr]
