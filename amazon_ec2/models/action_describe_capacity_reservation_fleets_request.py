from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityReservationFleetsRequest(SdkBaseModel):
    action: Literal["DescribeCapacityReservationFleets"] = Field(
        default="DescribeCapacityReservationFleets", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_fleet_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationFleetIds")
    """The IDs of the Capacity Reservation Fleets to describe."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. state - The state of the Fleet (submitted | modifying | active | partially_fulfilled |
    expiring | expired | cancelling | cancelled | failed). instance-match-criteria - The instance matching criteria for
    the Fleet. Only open is supported. tenancy - The tenancy of the Fleet (default | dedicated). allocation-strategy -
    The allocation strategy used by the Fleet. Only prioritized is supported."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCapacityReservationFleetsRequestDict(TypedDict):
    action: Literal["DescribeCapacityReservationFleets"]
    version: Literal["2016-11-15"]
    capacity_reservation_fleet_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
