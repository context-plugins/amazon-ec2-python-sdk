from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_target_response import (
    CapacityReservationTargetResponse,
    CapacityReservationTargetResponseDict,
)
from .enums.capacity_reservation_preference_capacity_reservation_specification_response import (
    CapacityReservationPreferenceCapacityReservationSpecificationResponseOrStr,
)


class CapacityReservationSpecificationResponse(SdkBaseModel):
    capacity_reservation_preference: Optional[
        CapacityReservationPreferenceCapacityReservationSpecificationResponseOrStr
    ] = Field(default=UNSET, alias="CapacityReservationPreference")
    """Describes the instance's Capacity Reservation preferences. Possible preferences include: open - The instance can
    run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). none
    - The instance avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand
    capacity."""

    capacity_reservation_target: Optional[CapacityReservationTargetResponse] = Field(
        default=UNSET, alias="CapacityReservationTarget"
    )


class CapacityReservationSpecificationResponseDict(TypedDict):
    capacity_reservation_preference: NotRequired[
        CapacityReservationPreferenceCapacityReservationSpecificationResponseOrStr
    ]
    capacity_reservation_target: NotRequired[CapacityReservationTargetResponseDict]
