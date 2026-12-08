from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_reservation import HostReservation, HostReservationDict


class DescribeHostReservationsResult(SdkBaseModel):
    host_reservation_set: Optional[list[HostReservation]] = Field(default=UNSET, alias="HostReservationSet")
    """Details about the reservation's configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeHostReservationsResultDict(TypedDict):
    host_reservation_set: NotRequired[list[HostReservationDict]]
    next_token: NotRequired[str]
