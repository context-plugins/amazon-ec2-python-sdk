from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_fleet import CapacityReservationFleet, CapacityReservationFleetDict


class DescribeCapacityReservationFleetsResult(SdkBaseModel):
    capacity_reservation_fleets: Optional[list[CapacityReservationFleet]] = Field(
        default=UNSET, alias="CapacityReservationFleets"
    )
    """Information about the Capacity Reservation Fleets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityReservationFleetsResultDict(TypedDict):
    capacity_reservation_fleets: NotRequired[list[CapacityReservationFleetDict]]
    next_token: NotRequired[str]
