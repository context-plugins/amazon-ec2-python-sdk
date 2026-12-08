from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.role import RoleOrStr
from .filter import Filter, FilterDict


class ActionDescribeCapacityReservationBillingRequestsRequest(SdkBaseModel):
    action: Literal["DescribeCapacityReservationBillingRequests"] = Field(
        default="DescribeCapacityReservationBillingRequests", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The ID of the Capacity Reservation."""

    role: RoleOrStr = Field(alias="Role")
    """Specify one of the following: odcr-owner - If you are the Capacity Reservation owner, specify this value to view
    requests that you have initiated. Not supported with the requested-by filter. unused-reservation-billing-owner - If
    you are the consumer account, specify this value to view requests that have been sent to you. Not supported with the
    unused-reservation-billing-owner filter."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. status - The state of the request (pending | accepted | rejected | cancelled | revoked |
    expired). requested-by - The account ID of the Capacity Reservation owner that initiated the request. Not supported
    if you specify requested-by for Role. unused-reservation-billing-owner - The ID of the consumer account to which the
    request was sent. Not supported if you specify unused-reservation-billing-owner for Role."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCapacityReservationBillingRequestsRequestDict(TypedDict):
    action: Literal["DescribeCapacityReservationBillingRequests"]
    version: Literal["2016-11-15"]
    capacity_reservation_ids: NotRequired[list[str]]
    role: RoleOrStr
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
