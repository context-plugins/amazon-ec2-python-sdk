from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_peer import RouteServerPeer, RouteServerPeerDict


class DeleteRouteServerPeerResult(SdkBaseModel):
    route_server_peer: Optional[RouteServerPeer] = Field(default=UNSET, alias="RouteServerPeer")


class DeleteRouteServerPeerResultDict(TypedDict):
    route_server_peer: NotRequired[RouteServerPeerDict]
