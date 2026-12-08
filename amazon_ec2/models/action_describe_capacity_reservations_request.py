from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityReservationsRequest(SdkBaseModel):
    action: Literal["DescribeCapacityReservations"] = Field(default="DescribeCapacityReservations", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The ID of the Capacity Reservation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. instance-type - The type of instance for which the Capacity Reservation reserves capacity.
    owner-id - The ID of the Amazon Web Services account that owns the Capacity Reservation. instance-platform - The
    type of operating system for which the Capacity Reservation reserves capacity. availability-zone - The Availability
    Zone of the Capacity Reservation. tenancy - Indicates the tenancy of the Capacity Reservation. A Capacity
    Reservation can have one of the following tenancy settings: default - The Capacity Reservation is created on
    hardware that is shared with other Amazon We"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCapacityReservationsRequestDict(TypedDict):
    action: Literal["DescribeCapacityReservations"]
    version: Literal["2016-11-15"]
    capacity_reservation_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
