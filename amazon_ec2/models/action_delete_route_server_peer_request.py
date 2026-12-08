from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteRouteServerPeerRequest(SdkBaseModel):
    action: Literal["DeleteRouteServerPeer"] = Field(default="DeleteRouteServerPeer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_peer_id: str = Field(alias="RouteServerPeerId")
    """The ID of the route server peer to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteRouteServerPeerRequestDict(TypedDict):
    action: Literal["DeleteRouteServerPeer"]
    version: Literal["2016-11-15"]
    route_server_peer_id: str
    dry_run: NotRequired[bool]
