from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionSearchLocalGatewayRoutesRequest(SdkBaseModel):
    action: Literal["SearchLocalGatewayRoutes"] = Field(default="SearchLocalGatewayRoutes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. prefix-list-id - The ID of the prefix list. route-search.exact-match - The exact match of
    the specified filter. route-search.longest-prefix-match - The longest prefix that matches the route.
    route-search.subnet-of-match - The routes with a subnet that match the specified CIDR filter.
    route-search.supernet-of-match - The routes with a CIDR that encompass the CIDR filter. For example, if you have
    10.0.1.0/29 and 10.0.1.0/31 routes in your route table and you specify supernet-of-match as 10.0.1.0/30, then the
    result returns 10.0.1.0/29. state - The state of the route. type -"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionSearchLocalGatewayRoutesRequestDict(TypedDict):
    action: Literal["SearchLocalGatewayRoutes"]
    version: Literal["2016-11-15"]
    local_gateway_route_table_id: str
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
