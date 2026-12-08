from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeHostReservationsRequest(SdkBaseModel):
    action: Literal["DescribeHostReservations"] = Field(default="DescribeHostReservations", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filter: Optional[list[Filter]] = Field(default=UNSET, alias="Filter")
    """The filters. instance-family - The instance family (for example, m4). payment-option - The payment option
    (NoUpfront | PartialUpfront | AllUpfront). state - The state of the reservation (payment-pending | payment-failed |
    active | retired). tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the filter
    name and the tag value as the filter value. For example, to find all resources that have a tag with the key Owner
    and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key of a
    tag assigned to the resource. Use"""

    host_reservation_id_set: Optional[list[str]] = Field(default=UNSET, alias="HostReservationIdSet")
    """The host reservation IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the returned nextToken value. This value can be between 5 and 500. If maxResults is
    given a larger value than 500, you receive an error."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class ActionDescribeHostReservationsRequestDict(TypedDict):
    action: Literal["DescribeHostReservations"]
    version: Literal["2016-11-15"]
    filter: NotRequired[list[FilterDict]]
    host_reservation_id_set: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
