from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeRouteServerEndpointsRequest(SdkBaseModel):
    action: Literal["DescribeRouteServerEndpoints"] = Field(default="DescribeRouteServerEndpoints", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="RouteServerEndpointIds")
    """The IDs of the route server endpoints to describe."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to apply to the describe request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeRouteServerEndpointsRequestDict(TypedDict):
    action: Literal["DescribeRouteServerEndpoints"]
    version: Literal["2016-11-15"]
    route_server_endpoint_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
