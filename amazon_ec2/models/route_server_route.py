from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.route_status import RouteStatusOrStr
from .route_server_route_installation_detail import (
    RouteServerRouteInstallationDetail,
    RouteServerRouteInstallationDetailDict,
)


class RouteServerRoute(SdkBaseModel):
    route_server_endpoint_id: Optional[str] = Field(default=UNSET, alias="RouteServerEndpointId")
    """The ID of the route server endpoint that received this route."""

    route_server_peer_id: Optional[str] = Field(default=UNSET, alias="RouteServerPeerId")
    """The ID of the route server peer that advertised this route."""

    route_installation_details: Optional[list[RouteServerRouteInstallationDetail]] = Field(
        default=UNSET, alias="RouteInstallationDetails"
    )
    """Details about the installation status of this route in route tables."""

    route_status: Optional[RouteStatusOrStr] = Field(default=UNSET, alias="RouteStatus")
    """The current status of the route in the routing database. Values are in-rib or in-fib depending on if the routes
    are in the RIB or the FIB database. The Routing Information Base (RIB) serves as a database that stores all the
    routing information and network topology data collected by a router or routing system, such as routes learned from
    BGP peers. The RIB is constantly updated as new routing information is received or existing routes change. This
    ensures that the route server always has the most current view of the network topology and can make optimal routing
    decisions. The Forwarding Informa"""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The destination CIDR block of the route."""

    as_paths: Optional[list[str]] = Field(default=UNSET, alias="AsPaths")
    """The AS path attributes of the BGP route."""

    med: Optional[int] = Field(default=UNSET, alias="Med")
    """The Multi-Exit Discriminator (MED) value of the BGP route."""

    next_hop_ip: Optional[str] = Field(default=UNSET, alias="NextHopIp")
    """The IP address for the next hop."""


class RouteServerRouteDict(TypedDict):
    route_server_endpoint_id: NotRequired[str]
    route_server_peer_id: NotRequired[str]
    route_installation_details: NotRequired[list[RouteServerRouteInstallationDetailDict]]
    route_status: NotRequired[RouteStatusOrStr]
    prefix: NotRequired[str]
    as_paths: NotRequired[list[str]]
    med: NotRequired[int]
    next_hop_ip: NotRequired[str]
