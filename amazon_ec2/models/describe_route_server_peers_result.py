from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_peer import RouteServerPeer, RouteServerPeerDict


class DescribeRouteServerPeersResult(SdkBaseModel):
    route_server_peers: Optional[list[RouteServerPeer]] = Field(default=UNSET, alias="RouteServerPeers")
    """Information about the described route server peers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeRouteServerPeersResultDict(TypedDict):
    route_server_peers: NotRequired[list[RouteServerPeerDict]]
    next_token: NotRequired[str]
