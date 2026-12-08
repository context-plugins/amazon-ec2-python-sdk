from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_bgp_options_request import RouteServerBgpOptionsRequest, RouteServerBgpOptionsRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateRouteServerPeerRequest(SdkBaseModel):
    action: Literal["CreateRouteServerPeer"] = Field(default="CreateRouteServerPeer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_endpoint_id: str = Field(alias="RouteServerEndpointId")
    """The ID of the route server endpoint for which to create a peer."""

    peer_address: str = Field(alias="PeerAddress")
    """The IPv4 address of the peer device."""

    bgp_options: RouteServerBgpOptionsRequest = Field(alias="BgpOptions")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the route server peer during creation."""


class ActionCreateRouteServerPeerRequestDict(TypedDict):
    action: Literal["CreateRouteServerPeer"]
    version: Literal["2016-11-15"]
    route_server_endpoint_id: str
    peer_address: str
    bgp_options: RouteServerBgpOptionsRequestDict
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
