from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_offering import HostOffering, HostOfferingDict


class DescribeHostReservationOfferingsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    offering_set: Optional[list[HostOffering]] = Field(default=UNSET, alias="OfferingSet")
    """Information about the offerings."""


class DescribeHostReservationOfferingsResultDict(TypedDict):
    next_token: NotRequired[str]
    offering_set: NotRequired[list[HostOfferingDict]]
