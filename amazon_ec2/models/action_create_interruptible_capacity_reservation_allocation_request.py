from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.zero_size_preference_variant_wscznv import ZeroSizePreferenceVariantWscznvOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateInterruptibleCapacityReservationAllocationRequest(SdkBaseModel):
    action: Literal["CreateInterruptibleCapacityReservationAllocation"] = Field(
        default="CreateInterruptibleCapacityReservationAllocation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the source Capacity Reservation from which to create the interruptible Capacity Reservation. Your
    Capacity Reservation must be in active state with no end date set and have available capacity for allocation."""

    instance_count: int = Field(alias="InstanceCount")
    """The number of instances to allocate from your source reservation. You can only allocate available instances (also
    called unused capacity)."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the interruptible Capacity Reservation during creation."""

    zero_size_preference: Optional[ZeroSizePreferenceVariantWscznvOrStr] = Field(
        default=UNSET, alias="ZeroSizePreference"
    )
    """Specifies the behavior for the interruptible Capacity Reservation when you reduce its allocation to zero
    instances. Specify retain to keep the interruptible Capacity Reservation active at zero capacity so that you can
    allocate instances to it again later. Specify default to cancel the interruptible Capacity Reservation and return
    the capacity to your source Capacity Reservation. The default value is default."""


class ActionCreateInterruptibleCapacityReservationAllocationRequestDict(TypedDict):
    action: Literal["CreateInterruptibleCapacityReservationAllocation"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    instance_count: int
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    zero_size_preference: NotRequired[ZeroSizePreferenceVariantWscznvOrStr]
