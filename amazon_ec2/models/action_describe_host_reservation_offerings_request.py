from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeHostReservationOfferingsRequest(SdkBaseModel):
    action: Literal["DescribeHostReservationOfferings"] = Field(
        default="DescribeHostReservationOfferings", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filter: Optional[list[Filter]] = Field(default=UNSET, alias="Filter")
    """The filters. instance-family - The instance family of the offering (for example, m4). payment-option - The
    payment option (NoUpfront | PartialUpfront | AllUpfront)."""

    max_duration: Optional[int] = Field(default=UNSET, alias="MaxDuration")
    """This is the maximum duration of the reservation to purchase, specified in seconds. Reservations are available in
    one-year and three-year terms. The number of seconds specified must be the number of seconds in a year
    (365x24x60x60) times one of the supported durations (1 or 3). For example, specify 94608000 for three years."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the returned nextToken value. This value can be between 5 and 500. If maxResults is
    given a larger value than 500, you receive an error."""

    min_duration: Optional[int] = Field(default=UNSET, alias="MinDuration")
    """This is the minimum duration of the reservation you'd like to purchase, specified in seconds. Reservations are
    available in one-year and three-year terms. The number of seconds specified must be the number of seconds in a year
    (365x24x60x60) times one of the supported durations (1 or 3). For example, specify 31536000 for one year."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The ID of the reservation offering."""


class ActionDescribeHostReservationOfferingsRequestDict(TypedDict):
    action: Literal["DescribeHostReservationOfferings"]
    version: Literal["2016-11-15"]
    filter: NotRequired[list[FilterDict]]
    max_duration: NotRequired[int]
    max_results: NotRequired[int]
    min_duration: NotRequired[int]
    next_token: NotRequired[str]
    offering_id: NotRequired[str]
