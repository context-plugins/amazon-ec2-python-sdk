from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionSearchTransitGatewayRoutesRequest(SdkBaseModel):
    action: Literal["SearchTransitGatewayRoutes"] = Field(default="SearchTransitGatewayRoutes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    filters: list[Filter] = Field(alias="Filters")
    """One or more filters. The possible values are: attachment.transit-gateway-attachment-id- The id of the transit
    gateway attachment. attachment.resource-id - The resource id of the transit gateway attachment.
    attachment.resource-type - The attachment resource type. Valid values are vpc | vpn | direct-connect-gateway |
    peering | connect. prefix-list-id - The ID of the prefix list. route-search.exact-match - The exact match of the
    specified filter. route-search.longest-prefix-match - The longest prefix that matches the route.
    route-search.subnet-of-match - The routes with a subnet that match the sp"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of routes to return. If a value is not provided, the default is 1000."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionSearchTransitGatewayRoutesRequestDict(TypedDict):
    action: Literal["SearchTransitGatewayRoutes"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_id: str
    filters: list[FilterDict]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
