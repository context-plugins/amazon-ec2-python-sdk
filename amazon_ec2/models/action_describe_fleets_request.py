from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeFleetsRequest(SdkBaseModel):
    action: Literal["DescribeFleets"] = Field(default="DescribeFleets", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    fleet_ids: Optional[list[str]] = Field(default=UNSET, alias="FleetIds")
    """The IDs of the EC2 Fleets. If a fleet is of type instant, you must specify the fleet ID, otherwise it does not
    appear in the response."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. activity-status - The progress of the EC2 Fleet ( error | pending-fulfillment | pending-termination
    | fulfilled). excess-capacity-termination-policy - Indicates whether to terminate running instances if the target
    capacity is decreased below the current EC2 Fleet size (true | false). fleet-state - The state of the EC2 Fleet
    (submitted | active | deleted | failed | deleted-running | deleted-terminating | modifying).
    replace-unhealthy-instances - Indicates whether EC2 Fleet should replace unhealthy instances (true | false). type -
    The type of request (instant | request | maintain)."""


class ActionDescribeFleetsRequestDict(TypedDict):
    action: Literal["DescribeFleets"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    fleet_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
