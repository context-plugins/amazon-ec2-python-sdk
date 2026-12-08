from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityBlockExtensionHistoryRequest(SdkBaseModel):
    action: Literal["DescribeCapacityBlockExtensionHistory"] = Field(
        default="DescribeCapacityBlockExtensionHistory", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The IDs of Capacity Block reservations that you want to display the history for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters availability-zone - The Availability Zone of the extension. availability-zone-id - The
    Availability Zone ID of the extension. capacity-block-extension-offering-id - The ID of the extension offering.
    capacity-block-extension-status - The status of the extension (payment-pending | payment-failed |
    payment-succeeded). capacity-reservation-id - The reservation ID of the extension. instance-type - The instance type
    of the extension."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCapacityBlockExtensionHistoryRequestDict(TypedDict):
    action: Literal["DescribeCapacityBlockExtensionHistory"]
    version: Literal["2016-11-15"]
    capacity_reservation_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
