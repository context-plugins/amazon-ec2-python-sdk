from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetCapacityReservationTargetRequest(SdkBaseModel):
    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The IDs of the Capacity Reservations in which to launch the instances."""

    capacity_reservation_resource_group_arns: Optional[list[str]] = Field(
        default=UNSET, alias="CapacityReservationResourceGroupArns"
    )
    """The ARNs of the Capacity Reservation Resource Groups in which to launch the instances."""


class FleetCapacityReservationTargetRequestDict(TypedDict):
    capacity_reservation_ids: NotRequired[list[str]]
    capacity_reservation_resource_group_arns: NotRequired[list[str]]
