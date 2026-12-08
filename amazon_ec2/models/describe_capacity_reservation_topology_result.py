from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_topology import CapacityReservationTopology, CapacityReservationTopologyDict


class DescribeCapacityReservationTopologyResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    capacity_reservations: Optional[list[CapacityReservationTopology]] = Field(
        default=UNSET, alias="CapacityReservations"
    )
    """Information about the topology of each Capacity Reservation."""


class DescribeCapacityReservationTopologyResultDict(TypedDict):
    next_token: NotRequired[str]
    capacity_reservations: NotRequired[list[CapacityReservationTopologyDict]]
