from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server import RouteServer, RouteServerDict


class DescribeRouteServersResult(SdkBaseModel):
    route_servers: Optional[list[RouteServer]] = Field(default=UNSET, alias="RouteServers")
    """Information about the described route servers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeRouteServersResultDict(TypedDict):
    route_servers: NotRequired[list[RouteServerDict]]
    next_token: NotRequired[str]
