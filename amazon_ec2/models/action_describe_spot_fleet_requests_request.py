from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeSpotFleetRequestsRequest(SdkBaseModel):
    action: Literal["DescribeSpotFleetRequests"] = Field(default="DescribeSpotFleetRequests", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    spot_fleet_request_ids: Optional[list[str]] = Field(default=UNSET, alias="SpotFleetRequestIds")
    """The IDs of the Spot Fleet requests."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeSpotFleetRequestsRequestDict(TypedDict):
    action: Literal["DescribeSpotFleetRequests"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    spot_fleet_request_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
