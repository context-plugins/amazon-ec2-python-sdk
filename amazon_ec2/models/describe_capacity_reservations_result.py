from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation import CapacityReservation, CapacityReservationDict


class DescribeCapacityReservationsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    capacity_reservations: Optional[list[CapacityReservation]] = Field(default=UNSET, alias="CapacityReservations")
    """Information about the Capacity Reservations."""


class DescribeCapacityReservationsResultDict(TypedDict):
    next_token: NotRequired[str]
    capacity_reservations: NotRequired[list[CapacityReservationDict]]
