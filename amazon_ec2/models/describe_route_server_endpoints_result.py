from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_endpoint import RouteServerEndpoint, RouteServerEndpointDict


class DescribeRouteServerEndpointsResult(SdkBaseModel):
    route_server_endpoints: Optional[list[RouteServerEndpoint]] = Field(default=UNSET, alias="RouteServerEndpoints")
    """Information about the described route server endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeRouteServerEndpointsResultDict(TypedDict):
    route_server_endpoints: NotRequired[list[RouteServerEndpointDict]]
    next_token: NotRequired[str]
