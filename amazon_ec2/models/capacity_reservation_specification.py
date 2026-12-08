from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_target import CapacityReservationTarget, CapacityReservationTargetDict
from .enums.capacity_reservation_preference import CapacityReservationPreferenceOrStr


class CapacityReservationSpecification(SdkBaseModel):
    capacity_reservation_preference: Optional[CapacityReservationPreferenceOrStr] = Field(
        default=UNSET, alias="CapacityReservationPreference"
    )
    """Indicates the instance's Capacity Reservation preferences. Possible preferences include:
    capacity-reservations-only - The instance will only run in a Capacity Reservation or Capacity Reservation group. If
    capacity isn't available, the instance will fail to launch. open - The instance can run in any open Capacity
    Reservation that has matching attributes (instance type, platform, Availability Zone, and tenancy). If capacity
    isn't available, the instance runs as an On-Demand Instance. none - The instance doesn't run in a Capacity
    Reservation even if one is available. The instance runs as an On-De"""

    capacity_reservation_target: Optional[CapacityReservationTarget] = Field(
        default=UNSET, alias="CapacityReservationTarget"
    )


class CapacityReservationSpecificationDict(TypedDict):
    capacity_reservation_preference: NotRequired[CapacityReservationPreferenceOrStr]
    capacity_reservation_target: NotRequired[CapacityReservationTargetDict]
