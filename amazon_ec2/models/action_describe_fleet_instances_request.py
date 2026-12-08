from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeFleetInstancesRequest(SdkBaseModel):
    action: Literal["DescribeFleetInstances"] = Field(default="DescribeFleetInstances", alias="Action")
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

    fleet_id: str = Field(alias="FleetId")
    """The ID of the EC2 Fleet."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. instance-type - The instance type."""


class ActionDescribeFleetInstancesRequestDict(TypedDict):
    action: Literal["DescribeFleetInstances"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    fleet_id: str
    filters: NotRequired[list[FilterDict]]
