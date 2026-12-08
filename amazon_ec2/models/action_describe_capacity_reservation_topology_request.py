from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityReservationTopologyRequest(SdkBaseModel):
    action: Literal["DescribeCapacityReservationTopology"] = Field(
        default="DescribeCapacityReservationTopology", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. You can't specify this parameter and the
    Capacity Reservation IDs parameter in the same request. Default: 10"""

    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The Capacity Reservation IDs. Default: Describes all your Capacity Reservations. Constraints: Maximum 10
    explicitly specified Capacity Reservation IDs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The name of the Availability Zone (for example, us-west-2a) or Local Zone (for
    example, us-west-2-lax-1b) that the Capacity Reservation is in. instance-type - The instance type (for example,
    p4d.24xlarge) or instance family (for example, p4d*). You can use the * wildcard to match zero or more characters,
    or the ? wildcard to match zero or one character."""


class ActionDescribeCapacityReservationTopologyRequestDict(TypedDict):
    action: Literal["DescribeCapacityReservationTopology"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    capacity_reservation_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
