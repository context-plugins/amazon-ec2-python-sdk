from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_target_response import (
    CapacityReservationTargetResponse,
    CapacityReservationTargetResponseDict,
)
from .enums.capacity_reservation_preference_launch_template_capacity_reservation_specification_response import (
    CapacityReservationPreferenceLaunchTemplateCapacityReservationSpecificationResponseOrStr,
)


class LaunchTemplateCapacityReservationSpecificationResponse(SdkBaseModel):
    capacity_reservation_preference: Optional[
        CapacityReservationPreferenceLaunchTemplateCapacityReservationSpecificationResponseOrStr
    ] = Field(default=UNSET, alias="CapacityReservationPreference")
    """Indicates the instance's Capacity Reservation preferences. Possible preferences include: open - The instance can
    run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). none
    - The instance avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand
    capacity."""

    capacity_reservation_target: Optional[CapacityReservationTargetResponse] = Field(
        default=UNSET, alias="CapacityReservationTarget"
    )


class LaunchTemplateCapacityReservationSpecificationResponseDict(TypedDict):
    capacity_reservation_preference: NotRequired[
        CapacityReservationPreferenceLaunchTemplateCapacityReservationSpecificationResponseOrStr
    ]
    capacity_reservation_target: NotRequired[CapacityReservationTargetResponseDict]
