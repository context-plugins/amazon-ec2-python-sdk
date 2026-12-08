from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationTargetResponse(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the targeted Capacity Reservation."""

    capacity_reservation_resource_group_arn: Optional[str] = Field(
        default=UNSET, alias="CapacityReservationResourceGroupArn"
    )
    """The ARN of the targeted Capacity Reservation group."""


class CapacityReservationTargetResponseDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    capacity_reservation_resource_group_arn: NotRequired[str]
